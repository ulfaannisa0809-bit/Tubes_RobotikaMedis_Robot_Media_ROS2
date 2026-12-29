import math
import time
from collections import deque

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist

# Koordinat denah rumah sakit di area TurtleSim (0 - 11)
LOKASI_RUANGAN = {
    'APOTEK': (5.54, 5.54),
    'POLI ANAK': (2.0, 9.0),
    'POLI GIGI': (9.0, 9.0),
    'POLI MATA': (2.0, 2.0),
    'POLI KULIT': (9.0, 2.0),
}


class RobotControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')

        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.status_pub = self.create_publisher(String, '/status_robot_obat', 10)
        self.req_sub = self.create_subscription(String, '/permintaan_obat', self.request_callback, 10)

        # Simpan posisi & arah kura-kura secara internal (dead reckoning)
        self.x = 5.54
        self.y = 5.54
        self.theta = 0.0
        self.last_time = time.time()

        self.antrean = deque()
        self.sedang_menuju = None
        self.waktu_tunggu_selesai = 0.0

        self.timer = self.create_timer(0.1, self.control_loop)
        self.kirim_status('Robot standby di APOTEK. Menunggu perintah apoteker...')

    def kirim_status(self, teks):
        msg = String()
        msg.data = teks
        self.status_pub.publish(msg)
        self.get_logger().info(teks)

    def request_callback(self, msg):
        data = msg.data.strip()

        if data == 'STOP':
            self.antrean.clear()
            self.sedang_menuju = None
            self.waktu_tunggu_selesai = 0.0
            self.cmd_pub.publish(Twist())
            self.kirim_status('STOP! Perintah dibatalkan oleh apoteker. Robot berhenti.')
            return

        if data == 'PULANG':
            self.antrean.clear()
            self.sedang_menuju = None
            self.waktu_tunggu_selesai = 0.0
            self.antrean.append(('APOTEK', 'Kembali ke Apotek'))
            self.kirim_status('Perintah diterima: robot segera kembali ke APOTEK.')
            return

        daftar_pesanan = [p.strip() for p in data.split(';') if p.strip()]
        rute_baru = []

        for item in daftar_pesanan:
            if '|' in item:
                poli, label = item.split('|', 1)
                poli = poli.strip().upper()
                label = label.strip()
            else:
                poli = item.strip().upper()
                label = 'Paket Obat (sudah ditakar apoteker)'

            if poli in LOKASI_RUANGAN and poli != 'APOTEK':
                self.antrean.append((poli, label))
                rute_baru.append(f'{poli} [{label}]')

        if rute_baru:
            self.antrean.append(('APOTEK', 'Kembali ke Markas'))
            self.kirim_status(f'Rute pengantaran: {" -> ".join(rute_baru)} -> APOTEK')

    def control_loop(self):
        now = time.time()
        dt = now - self.last_time
        self.last_time = now

        if now < self.waktu_tunggu_selesai:
            self.cmd_pub.publish(Twist())
            return

        if self.sedang_menuju is None:
            if len(self.antrean) > 0:
                poli, label = self.antrean.popleft()
                self.sedang_menuju = (poli, label)
                if poli == 'APOTEK':
                    self.kirim_status('Menuju kembali ke APOTEK...')
                else:
                    self.kirim_status(f'Mengantar ke {poli}: "{label}"')
            else:
                return

        poli, label = self.sedang_menuju
        target_x, target_y = LOKASI_RUANGAN[poli]

        dx = target_x - self.x
        dy = target_y - self.y
        jarak = math.hypot(dx, dy)

        twist = Twist()

        if jarak < 0.2:
            self.cmd_pub.publish(twist)
            if poli == 'APOTEK':
                self.kirim_status('Tiba di APOTEK. Siap menerima perintah berikutnya.')
            else:
                self.kirim_status(f'Tiba di {poli}! Paket "{label}" diterima. Menunggu 2 detik...')
                self.waktu_tunggu_selesai = now + 2.0
            self.sedang_menuju = None
            return

        sudut_target = math.atan2(dy, dx)
        selisih_sudut = sudut_target - self.theta
        while selisih_sudut > math.pi:
            selisih_sudut -= 2.0 * math.pi
        while selisih_sudut < -math.pi:
            selisih_sudut += 2.0 * math.pi

        if abs(selisih_sudut) > 0.12:
            twist.angular.z = 2.0 * selisih_sudut
            twist.linear.x = 0.0
        else:
            twist.linear.x = min(2.0, 1.5 * jarak)
            twist.angular.z = 1.5 * selisih_sudut

        # Update posisi estimasi internal
        self.theta += twist.angular.z * dt
        self.x += twist.linear.x * math.cos(self.theta) * dt
        self.y += twist.linear.x * math.sin(self.theta) * dt

        self.cmd_pub.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = RobotControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()