# Teleoperasi Robot Medis Pengantar Obat (Simulasi ROS2)

## 1. Profil Anggota Kelompok
| No | Nama | NIM | Peran & Tanggung Jawab |
|---|---|---|---|
| 1 | Ulfa Annisa | 123430081 | Perancangan Sistem ROS2 (Pembuatan Package & Node Publisher/Subscriber) serta Penyusunan Awal Repositori GitHub |
| 2 | Aprillia Cindy | 123430077 | Pengelolaan & Penyuntingan Dokumentasi GitHub |
| 3 | Caroline Chelsea Putri | 123430069 | Pengelolaan & Penyuntingan Dokumentasi GitHub |

---

## 2. Pendahuluan
Proyek ini merupakan prototipe awal sistem kendali jarak jauh (*teleoperasi*) untuk **robot medis pengantar obat** di ruang isolasi rumah sakit berbasis **ROS2 (*Robot Operating System 2*)**. Sistem ini dirancang untuk meminimalkan kontak fisik langsung antara tenaga medis dan pasien dengan memanfaatkan komunikasi *Publisher* dan *Subscriber* secara *real-time*.

**Arsitektur Komunikasi Sistem:**
* **Input Device (*Publisher* - `controller_node`):** Membaca perintah arah dari *keyboard* (`w`, `a`, `s`, `d`, `x`) dan mengirim pesan kecepatan ke topik `/turtle1/cmd_vel`.
* **Output Device 1 (*Subscriber* - `turtlesim_node`):** Simulator visual bawaan ROS2 yang merepresentasikan pergerakan robot pengantar obat menuju ruang pasien.
* **Output Device 2 (*Subscriber* - `monitor_node`):** Menampilkan catatan aktivitas (*log medis*) kecepatan linear dan angular robot di layar terminal.

---

## 3. Langkah-Langkah Pembuatan Sistem

### a. Persiapan Lingkungan (Ubuntu & ROS2)
Sistem dijalankan menggunakan Ubuntu Linux dengan ROS2 (Humble/Jazzy). Pastikan *environment* ROS2 sudah aktif di terminal:
```bash
source /opt/ros/humble/setup.bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc

### b. Membuat Workspace & Package ROS2
```bash
mkdir -p ~/ros2_medis_ws/src
cd ~/ros2_medis_ws/src
ros2 pkg create --build-type ament_python robot_obat --dependencies rclpy geometry_msgs
```

### c. Membuat Node Publisher & Subscriber
Masuk ke direktori kode package:

```bash
cd ~/ros2_medis_ws/src/robot_obat/robot_obat
```

#### 1. Node Publisher (`controller_node.py`)
Node ini membaca input tombol keyboard dan mempublikasikan pesan kecepatan (`Twist`) ke topik `/turtle1/cmd_vel`.

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class ControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.get_logger().info('=== KENDALI ROBOT PENGANTAR OBAT AKTIF ===')
        self.get_logger().info('Ketik: w (Maju) | s (Mundur) | a (Kiri) | d (Kanan) | x (Berhenti) | q (Keluar)')

    def send_command(self, key):
        msg = Twist()
        if key == 'w':
            msg.linear.x = 2.0
            self.get_logger().info('Perintah dikirim: MAJU menuju ruang pasien')
        elif key == 's':
            msg.linear.x = -2.0
            self.get_logger().info('Perintah dikirim: MUNDUR')
        elif key == 'a':
            msg.angular.z = 2.0
            self.get_logger().info('Perintah dikirim: BELOK KIRI')
        elif key == 'd':
            msg.angular.z = -2.0
            self.get_logger().info('Perintah dikirim: BELOK KANAN')
        elif key == 'x':
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.get_logger().info('Perintah dikirim: BERHENTI')
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    try:
        while rclpy.ok():
            key = input('Masukkan perintah (w/a/s/d/x/q): ').strip().lower()
            if key == 'q':
                break
            node.send_command(key)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### 2. Node Subscriber (`monitor_node.py`)
Node ini mendengarkan topik `/turtle1/cmd_vel` dan menampilkan *log* status pergerakan robot.

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription = self.create_subscription(
            Twist,
            '/turtle1/cmd_vel',
            self.listener_callback,
            10)
        self.get_logger().info('Monitor Status Robot Medis siap menerima data...')

    def listener_callback(self, msg):
        self.get_logger().info(
            f'[LOG MEDIS] Kecepatan Maju: {msg.linear.x:.1f} m/s | Kecepatan Belok: {msg.angular.z:.1f} rad/s'
        )

def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### d. Konfigurasi `setup.py` dan Build Workspace
Tambahkan kedua node ke dalam bagian `console_scripts` pada file `setup.py`:

```python
'console_scripts': [
    'controller_node = robot_obat.controller_node:main',
    'monitor_node = robot_obat.monitor_node:main',
],
```

Kemudian lakukan proses *build*:

```bash
cd ~/ros2_medis_ws
colcon build
source install/setup.bash
```

### e. Cara Menjalankan Sistem
Buka 4 terminal berbeda dan jalankan perintah berikut secara berurutan:

1. **Terminal 1 (Simulator Turtlesim):**
   ```bash
   ros2 run turtlesim turtlesim_node
   ```
2. **Terminal 2 (Node Subscriber - Monitor Log):**
   ```bash
   source ~/ros2_medis_ws/install/setup.bash
   ros2 run robot_obat monitor_node
   ```
3. **Terminal 3 (Node Publisher - Kendali Keyboard):**
   ```bash
   source ~/ros2_medis_ws/install/setup.bash
   ros2 run robot_obat controller_node
   ```
4. **Terminal 4 (Visualisasi RQT Graph):**
   ```bash
   rqt_graph
   ```

---

## 4. Struktur Folder (Tree Package)
*(Screenshot output perintah `tree` di dalam folder `~/ros2_medis_ws/src` akan ditambahkan di sini setelah instalasi dan pengujian ROS2 selesai)*

---

## 5. Arsitektur Node (RQT Graph)
*(Screenshot tampilan `rqt_graph` yang memperlihatkan node `/controller_node`, `/monitor_node`, `/turtlesim`, serta topik `/turtle1/cmd_vel` akan ditambahkan di sini)*

---

## 6. Kendala dan Troubleshooting
| No | Kendala yang Terjadi | Cara Mengatasi / Solusi |
|---|---|---|
| 1 | Kendala saat proses pengunduhan dan instalasi ROS2 di perangkat awal | Menyiapkan struktur repositori GitHub dan kerangka dokumentasi terlebih dahulu secara paralel sembari menyelesaikan instalasi ROS2 |
| 2 | *(Tambahkan kendala lain saat build/run ROS2 jika ditemui)* | *(Tuliskan solusi yang dilakukan)* |

---

## 7. Timeline Proyek
| Tanggal | Tahapan / Kegiatan | Penanggung Jawab | Status |
|---|---|---|---|
| 21 Des 2026 | Analisis soal UAS, pembagian peran kelompok, dan penentuan konsep proyek | Seluruh Anggota | Selesai |
| 22–23 Des 2026 | Studi literatur dasar ROS2, konsep *node* (*publisher*–*subscriber*), dan *topic* | Ulfa Annisa | Selesai |
| 24–26 Des 2026 | Perancangan alur sistem, persiapan lingkungan Ubuntu/ROS2, dan pembuatan skrip *node* | Ulfa Annisa | Proses |
| 27–29 Des 2026 | Pembuatan repositori GitHub, penyusunan struktur `README.md`, dan dokumentasi langkah teknis | Ulfa Annisa, Aprillia Cindy & Caroline Chelsea Putri | Proses |
| 30 Des 2026 | Instalasi & pengujian akhir sistem ROS2, serta pengambilan *screenshot* `tree` dan `rqt_graph` | Ulfa Annisa | Belum |
| 30–31 Des 2026 | Penyuntingan akhir tampilan GitHub, penambahan kendala/*troubleshooting*, dan unggah *screenshot* | Aprillia Cindy & Caroline Chelsea Putri | Belum |
| 31 Des 2026 | Finalisasi dokumentasi online dan pengumpulan tautan GitHub (batas akhir) | Seluruh Anggota | Belum |
