import math
import os
import random
import threading
import xml.etree.ElementTree as ET
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, DurabilityPolicy, ReliabilityPolicy
from sensor_msgs.msg import JointState
from std_msgs.msg import String


class JointStatePublisher(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')
        self.declare_parameter('robot_description', '')
        self.declare_parameter('use_gui', True)

        self.joint_positions = {}
        self.joint_limits = {}
        self.lock = threading.Lock()

        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)

        # Try to parse robot_description from parameter
        desc = self.get_parameter('robot_description').get_parameter_value().string_value
        if desc:
            self.parse_urdf(desc)
        else:
            # Fallback subscribe to /robot_description
            qos = QoSProfile(
                depth=1,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
                reliability=ReliabilityPolicy.RELIABLE,
            )
            self.sub = self.create_subscription(
                String,
                'robot_description',
                self.robot_description_callback,
                qos,
            )

        self.timer = self.create_timer(1.0 / 30.0, self.timer_callback)

    def robot_description_callback(self, msg: String):
        if not self.joint_positions:
            self.parse_urdf(msg.data)

    def parse_urdf(self, urdf_str: str):
        try:
            root = ET.fromstring(urdf_str)
            with self.lock:
                for joint in root.findall('joint'):
                    j_type = joint.attrib.get('type', '')
                    if j_type not in ('fixed', ''):
                        name = joint.attrib.get('name')
                        limit = joint.find('limit')
                        if limit is not None:
                            lower = float(limit.attrib.get('lower', -math.pi))
                            upper = float(limit.attrib.get('upper', math.pi))
                        else:
                            if j_type == 'prismatic':
                                lower, upper = -1.0, 1.0
                            else:
                                lower, upper = -math.pi, math.pi

                        self.joint_limits[name] = (lower, upper)
                        # Default position is 0.0 or clamped to range
                        pos = 0.0
                        if pos < lower:
                            pos = lower
                        elif pos > upper:
                            pos = upper
                        self.joint_positions[name] = pos

                self.get_logger().info(
                    f'Loaded {len(self.joint_positions)} non-fixed joints: {list(self.joint_positions.keys())}'
                )
        except Exception as e:
            self.get_logger().error(f'Failed to parse URDF: {e}')

    def timer_callback(self):
        if not self.joint_positions:
            return

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        with self.lock:
            msg.name = list(self.joint_positions.keys())
            msg.position = list(self.joint_positions.values())
        self.publisher_.publish(msg)

    def set_joint_position(self, name: str, value: float):
        with self.lock:
            if name in self.joint_positions:
                self.joint_positions[name] = value

    def randomize_joints(self):
        with self.lock:
            for name, (lower, upper) in self.joint_limits.items():
                self.joint_positions[name] = random.uniform(lower, upper)

    def center_joints(self):
        with self.lock:
            for name, (lower, upper) in self.joint_limits.items():
                pos = 0.0
                if pos < lower:
                    pos = lower
                elif pos > upper:
                    pos = upper
                self.joint_positions[name] = pos


def start_gui(node: JointStatePublisher):
    try:
        import tkinter as tk
        from tkinter import ttk
    except ImportError:
        node.get_logger().warn('tkinter not installed, running headless.')
        return

    # Wait up to 2 seconds for joints to be parsed
    for _ in range(20):
        if node.joint_positions:
            break
        rclpy.spin_once(node, timeout_sec=0.1)

    if not node.joint_positions:
        node.get_logger().warn('No non-fixed joints found or URDF not yet received. GUI will not display sliders.')
        return

    root = tk.Tk()
    root.title('Joint State Publisher')
    root.geometry('450x550')

    main_frame = ttk.Frame(root, padding='10')
    main_frame.pack(fill=tk.BOTH, expand=True)

    header = ttk.Label(main_frame, text='Joint Controls', font=('Helvetica', 12, 'bold'))
    header.pack(pady=5)

    canvas = tk.Canvas(main_frame, borderwidth=0)
    scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas)

    scrollable_frame.bind(
        '<Configure>',
        lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
    )
    canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
    canvas.configure(yscrollcommand=scrollbar.set)

    sliders = {}
    value_labels = {}

    with node.lock:
        joint_names = list(node.joint_positions.keys())

    for name in joint_names:
        lower, upper = node.joint_limits[name]
        current = node.joint_positions[name]

        j_frame = ttk.LabelFrame(scrollable_frame, text=name, padding='5')
        j_frame.pack(fill=tk.X, expand=True, pady=4, padx=5)

        val_label = ttk.Label(j_frame, text=f'{current:.2f}')
        val_label.pack(side=tk.RIGHT, padx=5)
        value_labels[name] = val_label

        def make_cmd(j_name=name, v_lbl=val_label):
            return lambda val: (
                node.set_joint_position(j_name, float(val)),
                v_lbl.config(text=f'{float(val):.2f}')
            )

        slider = ttk.Scale(
            j_frame,
            from_=lower,
            to=upper,
            value=current,
            command=make_cmd()
        )
        slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        sliders[name] = slider

    canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def on_randomize():
        node.randomize_joints()
        for name, slider in sliders.items():
            val = node.joint_positions[name]
            slider.set(val)
            value_labels[name].config(text=f'{val:.2f}')

    def on_center():
        node.center_joints()
        for name, slider in sliders.items():
            val = node.joint_positions[name]
            slider.set(val)
            value_labels[name].config(text=f'{val:.2f}')

    btn_frame = ttk.Frame(main_frame, padding='5')
    btn_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=5)

    rand_btn = ttk.Button(btn_frame, text='Randomize', command=on_randomize)
    rand_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)

    center_btn = ttk.Button(btn_frame, text='Center', command=on_center)
    center_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=5)

    def update_loop():
        try:
            rclpy.spin_once(node, timeout_sec=0.0)
            root.after(30, update_loop)
        except Exception:
            root.destroy()

    root.after(30, update_loop)
    root.protocol('WM_DELETE_WINDOW', root.destroy)
    root.mainloop()


def main(args=None):
    rclpy.init(args=args)
    node = JointStatePublisher()

    use_gui = node.get_parameter('use_gui').get_parameter_value().bool_value
    has_display = bool(os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY'))

    if use_gui and has_display:
        start_gui(node)
    else:
        rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
