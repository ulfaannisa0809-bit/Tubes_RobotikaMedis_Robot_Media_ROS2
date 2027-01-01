# 🏥 Smart Hospital Delivery System (Simulasi ROS 2 & TurtleSim)

## 1. Profil Anggota Kelompok

| No | Nama | NIM | Peran & Tanggung Jawab |
| :--- | :--- | :--- | :--- |
| 1 | Ulfa Annisa | 123430081 | Perancangan Sistem ROS2 (Pembuatan Package & Controller) serta Penyusunan Repositori GitHub |
| 2 | Aprillia Cindy | 123430077 | Subscriber dan Controller, Pengelolaan & Penyuntingan Dokumentasi GitHub |
| 3 | Caroline Chelsea Putri | 123430069 | Subscriber dan Controller, Pengelolaan & Penyuntingan Dokumentasi GitHub |

---

## 2. Pendahuluan

Proyek ini merupakan pengembangan sistem cerdas berbasis **ROS 2 (Robot Operating System 2)** untuk mensimulasikan **robot pengantar obat otomatis di rumah sakit** (*Smart Hospital Delivery System*) menggunakan simulator **TurtleSim**. Sistem ini dirancang untuk meminimalkan kontak fisik langsung antara tenaga medis dan pasien sekaligus mengotomatisasi pengantaran obat dari **Apotek** ke berbagai poli (**Poli Anak, Poli Gigi, Poli Mata, dan Poli Kulit**).

Pada sistem akhir ini, **Apoteker** dapat mengirimkan perintah pengantaran satu atau beberapa poli sekaligus melalui *keyboard* beserta label obatnya. Robot akan menghitung arah secara otomatis, berhenti sejenak di setiap poli tujuan, lalu kembali ke **Apotek** (titik tengah), sementara status perjalanannya dipantau secara *real-time* oleh **Perawat**.

## Spesifikasi Perangkat dan Software

Pengembangan Smart Hospital Delivery System dilakukan menggunakan perangkat komputer dengan sistem operasi Windows 11 dan lingkungan pengembangan ROS 2 berbasis Pixi. Perangkat lunak dan teknologi yang digunakan disesuaikan dengan kebutuhan implementasi komunikasi antarnode, pengendalian pergerakan robot, serta visualisasi simulasi.

### A. Spesifikasi Perangkat Keras

| No. | Komponen | Keterangan |
|---|---|---|
| 1 | Perangkat | Laptop/Komputer |
| 2 | Sistem Operasi | Windows 11 |
| 3 | Keyboard | Sebagai media input perintah apoteker |
| 4 | Layar Monitor | Menampilkan simulasi TurtleSim dan terminal pemantauan |

### B. Spesifikasi Perangkat Lunak

| No. | Software/Teknologi | Fungsi |
|---|---|---|
| 1 | ROS 2 Lyrical | Framework komunikasi dan pengembangan sistem robotika |
| 2 | Pixi | Pengelolaan lingkungan dan dependensi ROS 2 |
| 3 | Python | Bahasa pemrograman untuk pembuatan node |
| 4 | rclpy | Library Python untuk berkomunikasi dengan ROS 2 |
| 5 | TurtleSim | Simulator visual pergerakan robot |
| 6 | RQT Graph | Visualisasi hubungan komunikasi antarnode dan topic |
| 7 | Command Prompt (CMD) | Menjalankan node dan simulator |
| 8 | GitHub | Penyimpanan repositori dan dokumentasi proyek |
| 9 | Notepad | Pembuatan dan penyuntingan file Python |

### C. Library dan Tipe Pesan

Beberapa library dan tipe pesan ROS 2 yang digunakan dalam sistem meliputi:

- `rclpy`: Menginisialisasi node serta mengatur komunikasi Publisher dan Subscriber.
- `std_msgs.msg.String`: Mengirimkan data berupa teks, seperti permintaan pengantaran dan informasi status robot.
- `geometry_msgs.msg.Twist`: Mengirimkan perintah kecepatan linear dan angular untuk mengendalikan gerakan robot.
- `math`: Melakukan perhitungan jarak dan sudut navigasi.
- `time`: Menghitung selang waktu pergerakan robot.
- `collections.deque`: Mengelola antrean tujuan pengantaran menggunakan prinsip FIFO (*First In, First Out*).

### Arsitektur Komunikasi Node (Sistem Akhir)

```mermaid
graph LR
    A((apoteker_node)) -->|/permintaan_obat<br/>std_msgs/String| C((controller_node))
    C -->|/turtle1/cmd_vel<br/>geometry_msgs/Twist| T((turtlesim))
    C -->|/status_robot_obat<br/>std_msgs/String| M((monitor_node))
```

* **`apoteker_node` (`request_obat_node.py`) — *Publisher*:** Menerima input kode rute (`1–4`, `P`, `S`) dan label obat dari *keyboard*, lalu mengirim pesan ke topik `/permintaan_obat`.
* **`controller_node` (`controller_node.py`) — *Subscriber & Publisher*:** Memproses antrean rute, menghitung navigasi gerak menuju koordinat poli secara otomatis (*dead reckoning*), mengirim perintah kecepatan ke `/turtle1/cmd_vel`, serta melaporkan status ke `/status_robot_obat`.
* **`monitor_node` (`monitor_node.py`) — *Subscriber*:** Menampilkan catatan aktivitas (*log*) perjalanan robot di terminal untuk dipantau perawat.
* **`turtlesim` (`turtlesim_node.exe`) — *Output Device*:** Simulator visual yang merepresentasikan pergerakan robot pengantar obat di denah rumah sakit.

## Struktur Komunikasi Topic ROS 2

Komunikasi dalam Smart Hospital Delivery System menggunakan mekanisme Publisher–Subscriber melalui beberapa topic ROS 2. Setiap node memiliki tanggung jawab dalam mengirimkan maupun menerima informasi sesuai dengan fungsi yang dijalankan.

| No. | Nama Topic | Tipe Pesan | Publisher | Subscriber | Fungsi |
|---|---|---|---|---|---|
| 1 | `/permintaan_obat` | `std_msgs/String` | `apoteker_node` | `controller_node` | Mengirimkan tujuan pengantaran dan label obat |
| 2 | `/turtle1/cmd_vel` | `geometry_msgs/Twist` | `controller_node` | `turtlesim_node` | Mengirimkan perintah gerakan robot |
| 3 | `/status_robot_obat` | `std_msgs/String` | `controller_node` | `monitor_node` | Mengirimkan informasi status perjalanan robot |

### Penjelasan Komunikasi

1. **Topic `/permintaan_obat`**

   Digunakan untuk mengirimkan instruksi dari apoteker menuju controller. Informasi yang dikirimkan berupa nama poli dan label paket obat yang akan diantarkan.

2. **Topic `/turtle1/cmd_vel`**

   Digunakan untuk mengirimkan perintah kecepatan linear dan angular dari controller menuju simulator TurtleSim agar robot dapat bergerak sesuai koordinat tujuan.

3. **Topic `/status_robot_obat`**

   Digunakan untuk menyampaikan informasi perjalanan robot dari controller menuju monitor. Informasi tersebut mencakup kondisi standby, keberangkatan, kedatangan di poli, waktu tunggu, dan perjalanan kembali ke apotek.

Dengan pembagian topic tersebut, setiap node dapat menjalankan fungsinya secara terpisah tetapi tetap terhubung melalui sistem komunikasi ROS 2.
---

## 3. Tahap Awal: Percobaan & Pemahaman Sistem

Sebelum membangun sistem pengantaran obat otomatis multi-poli, kami membuat prototipe awal (**Teleoperasi Robot Medis — `robot_obat`**) untuk memahami konsep dasar *Publisher–Subscriber* pada ROS 2:
* Menggunakan `controller_node.py` sebagai *Publisher* yang membaca tombol `w, a, s, d, x` dari *keyboard* dan mengirim pesan `geometry_msgs/Twist` ke topik `/turtle1/cmd_vel`.
* Menggunakan `monitor_node.py` sebagai *Subscriber* untuk mencetak log kecepatan linear (`linear.x`) dan sudut (`angular.z`).
* Menggunakan `turtlesim` sebagai simulator visual awal.

Dari tahap percobaan ini, kami memahami alur komunikasi topik ROS 2 sekaligus menemukan berbagai kendala teknis pada lingkungan **Windows 11 (`pixi`)** yang kemudian disempurnakan menjadi sistem akhir **Smart Hospital Delivery System (`robot_apotek`)**.

---

## 4. Langkah-Langkah Pembuatan & Penjelasan Tab Terminal

### A. Persiapan Lingkungan (Windows 11 & ROS 2 Pixi)
Buka **Command Prompt (CMD)**, masuk ke direktori ROS 2 `pixi`, lalu aktifkan lingkungan kerjanya:

```cmd
cd C:\pixi2\ros2-windows
set CONDA_OVERRIDE_CUDA=12.8
pixi shell
call local_setup.bat
```

### B. Membuat Folder Package
```cmd
mkdir C:\ros2_ws\src\robot_apotek
cd C:\ros2_ws\src\robot_apotek
```

Di dalam folder `C:\ros2_ws\src\robot_apotek`, dibuat 3 file node Python menggunakan Notepad:
1. **`monitor_node.py`** — Layar Pantau Perawat (*Subscriber* `/status_robot_obat`)
2. **`controller_node.py`** — Otak Navigasi Robot (*Subscriber* `/permintaan_obat`, *Publisher* `/turtle1/cmd_vel` & `/status_robot_obat` menggunakan metode *dead reckoning*)
3. **`request_obat_node.py`** — Terminal Kendali Apoteker (*Publisher* ke `/permintaan_obat`)

### C. Pembagian Fungsi 5 Tab Terminal Saat Pengerjaan
Dalam proses pengujian sistem, terdapat 5 tab Command Prompt (CMD) dengan fungsi masing-masing:

| Tab | Fungsi / Peran | Perintah yang Dijalankan |
| :--- | :--- | :--- |
| **Tab 1** | Pembuatan folder & file node (setup awal via Notepad) | `mkdir C:\ros2_ws\src\robot_apotek`, `notepad ...` *(bisa ditutup setelah file selesai dibuat)* |
| **Tab 2** | **Layar Pantau Perawat** (`monitor_node.py`) | `python C:\ros2_ws\src\robot_apotek\monitor_node.py` |
| **Tab 3** | **Terminal Kendali Apoteker** (`request_obat_node.py`) — tempat input perintah rute (`1,3`, `4,3`, `2,1`, `P`, `S`) | `python C:\ros2_ws\src\robot_apotek\request_obat_node.py` |
| **Tab 4** | **Simulator Robot** (`turtlesim_node.exe`) — memunculkan jendela biru kura-kura | `Lib\turtlesim\turtlesim_node.exe` |
| **Tab 5** | **Otak Navigasi Robot** (`controller_node.py`) — menghitung arah & menggerakkan kura-kura | `python C:\ros2_ws\src\robot_apotek\controller_node.py` |

*(Catatan: Untuk menampilkan visualisasi **`rqt_graph`**, dibuka tab baru dengan perintah `python Lib\rqt_graph\rqt_graph-script.py` sementara keempat tab utama tetap menyala).*

---

## 5. Kode Program Utama (`robot_apotek`)

### 1. `monitor_node.py` (Layar Pantau Perawat)

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription = self.create_subscription(
            String,
            '/status_robot_obat',
            self.listener_callback,
            10,
        )
        self.get_logger().info('Monitor Node siap memantau perjalanan robot obat!')

    def listener_callback(self, msg):
        self.get_logger().info(f'[STATUS] {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

**Penjelasan Kode:**
- **Inisialisasi Node (`MonitorNode`):** Membuat node bernama `monitor_node` yang berperan murni sebagai **Subscriber**.
- **Berlangganan Topik (`/status_robot_obat`):** Menggunakan `create_subscription` dengan tipe pesan `std_msgs/String` dan ukuran antrean (*queue size*) `10` untuk mendengarkan setiap pembaruan status dari `controller_node`.
- **Callback (`listener_callback`):** Setiap kali ada pesan status masuk, fungsi ini otomatis mencetaknya ke terminal dengan awalan `[STATUS]` agar mudah dipantau secara *real-time* oleh perawat.
- **Siklus Hidup (`rclpy.spin`):** Menjaga node tetap berjalan terus-menerus untuk menunggu pesan baru hingga dihentikan secara manual (`Ctrl+C`).

---

### 2. `controller_node.py` (Otak Navigasi Robot — Dead Reckoning)

```python
import math
import time
from collections import deque

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist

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
```

**Penjelasan Kode:**
- **Pemetaan Koordinat (`LOKASI_RUANGAN`):** Menyimpan posisi tetap $(x, y)$ setiap ruangan pada bidang TurtleSim, dengan `APOTEK` di titik tengah `(5.54, 5.54)` dan keempat poli berada di sudut-sudut area simulasi.
- **Komunikasi Ganda (*Publisher & Subscriber*):**
  - *Subscriber* `/permintaan_obat` untuk menerima instruksi rute dari apoteker.
  - *Publisher* `/turtle1/cmd_vel` (`geometry_msgs/Twist`) untuk menggerakkan roda/kura-kura.
  - *Publisher* `/status_robot_obat` (`std_msgs/String`) untuk melapor ke `monitor_node`.
- **Manajemen Antrean & Perintah Darurat (`request_callback`):**
  - Menggunakan `deque` untuk menyimpan antrean multi-poli secara berurutan (FIFO).
  - Format pesan yang diproses adalah `POLI|Label Obat` yang dipisahkan tanda `;`. Setelah semua poli masuk antrean, robot otomatis menambahkan `APOTEK` di akhir rute.
  - Mendukung perintah prioritas **`STOP`** (mengosongkan antrean dan menghentikan robot seketika) serta **`PULANG`** (membatalkan rute lain dan langsung kembali ke Apotek).
- **Navigasi Otomatis *Dead Reckoning* (`control_loop`):**
  - Dijalankan setiap `0.1` detik (10 Hz). Menghitung jarak (`math.hypot`) dan sudut hadap (`math.atan2`) dari posisi saat ini menuju target.
  - Jika selisih sudut masih besar (`> 0.12` rad), robot akan **berputar di tempat terlebih dahulu** (`angular.z`). Setelah arah lurus, robot **maju** (`linear.x`) dengan kecepatan proporsional agar melambat saat mendekati tujuan.
  - Karena modul `turtlesim.msg` (`Pose`) tidak tersedia di `pixi` Windows, posisi $(x, y, \theta)$ diperbarui secara matematis menggunakan rumus kinematika sederhana berdasarkan kecepatan dan selang waktu `dt`.
  - Ketika jarak `< 0.2`, robot dianggap tiba, berhenti selama **2 detik** di poli tujuan (simulasi serah terima obat), lalu melanjutkan ke tujuan berikutnya.

---

### 3. `request_obat_node.py` (Terminal Kendali Apoteker)

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

DAFTAR_POLI = {
    '1': 'POLI ANAK',
    '2': 'POLI GIGI',
    '3': 'POLI MATA',
    '4': 'POLI KULIT',
}


class ApotekerNode(Node):
    def __init__(self):
        super().__init__('apoteker_node')
        self.publisher_ = self.create_publisher(String, '/permintaan_obat', 10)
        self.get_logger().info('Terminal Apoteker aktif! Siap memberi perintah ke robot.')

    def kirim(self, perintah):
        msg = String()
        msg.data = perintah
        self.publisher_.publish(msg)
        self.get_logger().info(f'Perintah dikirim: {perintah}')


def main(args=None):
    rclpy.init(args=args)
    node = ApotekerNode()

    print('\n=== TERMINAL KENDALI APOTEKER (PENGIRIM PERINTAH) ===')
    print('  1. Antar ke POLI ANAK  (Kiri Atas)')
    print('  2. Antar ke POLI GIGI  (Kanan Atas)')
    print('  3. Antar ke POLI MATA  (Kiri Bawah)')
    print('  4. Antar ke POLI KULIT (Kanan Bawah)')
    print('  P. Perintah pulang ke APOTEK sekarang')
    print('  S. STOP darurat / batalkan antrean')
    print('  0. Keluar')
    print('Tips: Bisa sekali jalan! Contoh: 1,3 (Poli Anak lalu Poli Mata)')
    print('=====================================================')

    try:
        while rclpy.ok():
            pilihan = input('\nMasukkan perintah (1/2/3/4, P, S, atau 0): ').strip().upper()

            if pilihan == '0':
                break
            elif pilihan == 'S':
                node.kirim('STOP')
                print('-> Perintah STOP darurat dikirim ke robot!')
                continue
            elif pilihan == 'P':
                node.kirim('PULANG')
                print('-> Perintah kembali ke APOTEK dikirim!')
                continue

            kode_list = [k.strip() for k in pilihan.split(',') if k.strip() in DAFTAR_POLI]
            if not kode_list:
                print('Perintah tidak valid. Masukkan 1-4, P, S, atau 0.')
                continue

            paket_list = []
            for kode in kode_list:
                poli = DAFTAR_POLI[kode]
                label = input(f'  Label/paket obat untuk {poli} (misal: Paket #01 - sesuai resep): ').strip()
                if not label:
                    label = 'Paket Obat (sudah ditakar apoteker)'
                paket_list.append(f'{poli}|{label}')

            node.kirim(';'.join(paket_list))
            print('-> Tugas pengantaran dikirim! Robot segera berangkat.')
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

**Penjelasan Kode:**
- **Inisialisasi Node (`ApotekerNode`):** Membuat node bernama `apoteker_node` yang berperan sebagai **Publisher** ke topik `/permintaan_obat`.
- **Pemetaan Kode Menu (`DAFTAR_POLI`):** Mengonversi angka input singkat (`1`–`4`) menjadi nama poli lengkap (`POLI ANAK`, `POLI GIGI`, `POLI MATA`, `POLI KULIT`).
- **Dukungan Multi-Rute & Label Obat:**
  - Apoteker dapat memasukkan satu kode (misal: `1`) atau beberapa kode sekaligus dipisahkan koma (misal: `1,3`).
  - Sistem akan meminta input **label/nama obat** untuk setiap poli yang dipilih. Jika dikosongkan, otomatis terisi label default.
  - Data kemudian digabungkan menjadi format string terstruktur `POLI|Label;POLI|Label` sebelum dipublikasikan ke `controller_node`.
- **Perintah Cepat:** Menyediakan tombol `P` untuk memanggil robot kembali ke Apotek, `S` untuk penghentian darurat (*emergency stop*), dan `0` untuk keluar dari program.

---
## 6. Dokumentasi & Screenshot Hasil

### A. Tree Folder Package
<img width="344" height="448" alt="image" src="https://github.com/user-attachments/assets/5d98e288-1bc8-44ad-9fc6-e0478337111b" />
---

> **Penjelasan Gambar:**
>
> Tangkapan layar perintah `tree` di atas menunjukkan struktur direktori *workspace* `C:\ros2_ws\src` yang berisi dua folder utama:
>
> 1. **`robot_apotek` (Sistem Akhir):** Berisi tiga skrip Python inti (`controller_node.py`, `monitor_node.py`, dan `request_obat_node.py`) yang menjalankan simulasi pengantaran obat otomatis multi-poli secara langsung tanpa *build* tambahan.
> 2. **`robot_obat` (Prototipe Awal):** Merupakan package ROS 2 lengkap (`package.xml`, `setup.py`, `setup.cfg`, dan folder `test`) dari tahap eksperimen awal teleoperasi keyboard sebelum sistem disederhanakan dan disesuaikan untuk lingkungan `pixi` Windows.

---
### B. Hasil Simulasi TurtleSim & Log Monitor
<img width="932" height="378" alt="image" src="https://github.com/user-attachments/assets/2c3f9c59-ec47-420d-8290-fbbb0e5d4888" />

<img width="924" height="458" alt="image" src="https://github.com/user-attachments/assets/1ff8d05e-217f-47f6-b208-f3803482c0f4" />
---

> **Penjelasan Gambar:**
>
> - **Gambar Atas (Terminal Kendali Apoteker):** Menampilkan empat pengujian skenario pengiriman multi-poli secara berurutan:
>   1. Rute `1,3` — Mengantar *Sirup Demam* ke **Poli Anak**, lalu *Tetes Mata* ke **Poli Mata**.
>   2. Rute `4,3` — Mengantar *Salep Kulit* ke **Poli Kulit**, lalu *Obat Tetes mata* ke **Poli Mata**.
>   3. Rute `2,1` — Mengantar *Obat Pereda Nyeri gigi* ke **Poli Gigi**, lalu *Obat batuk anak sirup* ke **Poli Anak**.
>   4. Rute `3,4` — Mengantar *Tetes Mata* ke **Poli Mata**, lalu *Salep Iritasi* ke **Poli Kulit**.
> - **Gambar Bawah (Simulator TurtleSim):** Menampilkan lintasan putih yang digambar oleh kura-kura (robot) selama menjalankan keempat misi di atas. Terlihat pola garis segitiga yang menghubungkan **Apotek** di titik tengah menuju sudut-sudut poli tujuan, lalu kembali lagi ke titik tengah setelah setiap misi selesai.

---

### C. Visualisasi RQT Graph
<img width="1095" height="408" alt="image" src="https://github.com/user-attachments/assets/d446fdde-3ce6-4f33-972d-3772c87ca562" />
---

> **Penjelasan Gambar:**
>
> Diagram `rqt_graph` di atas memvalidasi alur komunikasi antar-node ROS 2 secara langsung saat sistem berjalan:
>
> - **`/apoteker_node`** mengirim perintah rute dan label obat melalui topik **`/permintaan_obat`** menuju **`/controller_node`**.
> - **`/controller_node`** memproses rute dan meneruskan perintah gerak melalui topik **`/turtle1/cmd_vel`** ke simulator **`/turtlesim`**.
> - **`/controller_node`** juga mengirimkan log status perjalanan ke topik **`/status_robot_obat`** yang dipantau oleh **`/monitor_node`**.

---

## 7. Kendala dan Pemecahan Masalah

| No | Kendala yang Terjadi | Cara Mengatasi / Solusi |
| :--- | :--- | :--- |
| 1 | Kendala saat proses pengunduhan dan instalasi ROS 2 awal di perangkat | Menyiapkan struktur repositori GitHub dan kerangka dokumentasi secara paralel, serta beralih menggunakan distribusi ROS 2 Lyrical berbasis `pixi` di Windows 11. |
| 2 | `ModuleNotFoundError: No module named 'turtlesim'` saat menjalankan `controller_node.py` | Paket Python `turtlesim.msg` (`Pose`) tidak tersedia di environment `pixi` Windows. Solusinya adalah merombak logika navigasi menggunakan metode ***dead reckoning*** (menghitung estimasi posisi `x, y, theta` berdasarkan kecepatan dan selang waktu `dt`). |
| 3 | `ros2 run turtlesim turtlesim_node` gagal (`failed to create process`) dan perintah CLI `ros2 node list` / `ros2 topic list` tidak dapat dijalankan | *Wrapper* CLI `ros2` di `pixi` Windows tidak dapat membuat sub-proses. Solusinya adalah menjalankan simulator secara langsung melalui `Lib\turtlesim\turtlesim_node.exe`. |
| 4 | `rqt_graph` menampilkan error `plugin.xml not found` dan tampilan oval kosong | Keterbatasan paket `rqt_gui_cpp` dan *renderer* Graphviz di Windows `pixi`. Solusinya adalah menjalankan langsung melalui `python Lib\rqt_graph\rqt_graph-script.py`, mengatur filter tampilan **`Nodes only`**, mencentang filter node, dan melengkapi diagram arsitektur menggunakan **Mermaid** di GitHub. |

---

## 8. Timeline Proyek

| Tanggal | Tahapan / Kegiatan | Penanggung Jawab | Status |
| :--- | :--- | :--- | :--- |
| 21 Des 2026 | Analisis soal UAS, pembagian peran kelompok, dan penentuan konsep proyek | Seluruh Anggota | Selesai |
| 22–23 Des 2026 | Studi literatur dasar ROS 2, konsep node (*publisher–subscriber*), dan topik | Ulfa Annisa | Selesai |
| 24–26 Des 2026 | Perancangan prototipe awal (`robot_obat`) & persiapan lingkungan ROS 2 | Ulfa Annisa | Selesai |
| 27–29 Des 2026 | Pembuatan repositori GitHub, penyusunan struktur `README.md`, dan dokumentasi awal | Ulfa Annisa, Aprillia Cindy & Caroline Chelsea Putri | Selesai |
| 29 Des 2026 | Pengembangan sistem akhir (`robot_apotek`), pengujian multi-poli `TurtleSim`, serta pengambilan screenshot `tree` dan `rqt_graph` | Ulfa Annisa | Selesai |
| 30 Des 2026 | Penyuntingan akhir tampilan GitHub, penambahan kendala/solusi, dan unggah tangkapan layar | Aprillia Cindy & Caroline Chelsea Putri | Proses |
| 30 Des 2026 | Finalisasi dokumentasi online dan pengumpulan repositori GitHub (batas akhir) | Seluruh Anggota | Selesai |

---

## 9. Tujuan Proyek

Pengembangan Smart Hospital Delivery System bertujuan untuk:

- Mengimplementasikan konsep Publisher–Subscriber pada ROS 2 dalam bidang robotika medis.
- Mengembangkan simulasi robot pengantar obat dengan navigasi otomatis berbasis koordinat.
- Mengimplementasikan sistem antrean pengantaran obat dengan beberapa tujuan (multi-poli).
- Mengembangkan sistem pemantauan status perjalanan robot secara real-time.
- Mengevaluasi fungsionalitas komunikasi antarnode dan navigasi robot menggunakan TurtleSim.

---

## 10. Pemetaan Lokasi Rumah Sakit

Area simulasi TurtleSim dibagi menjadi lima lokasi yang merepresentasikan ruangan di lingkungan rumah sakit. Apotek ditempatkan pada titik tengah sebagai posisi awal dan akhir perjalanan robot, sedangkan keempat poli ditempatkan pada koordinat yang berbeda sebagai tujuan pengantaran obat.

| No. | Lokasi | Koordinat (X, Y) | Fungsi |
| :---: | :--- | :---: | :--- |
| 1 | Apotek | (5.54, 5.54) | Titik awal dan akhir perjalanan robot |
| 2 | Poli Anak | (2.0, 9.0) | Tujuan pengantaran obat |
| 3 | Poli Gigi | (9.0, 9.0) | Tujuan pengantaran obat |
| 4 | Poli Mata | (2.0, 2.0) | Tujuan pengantaran obat |
| 5 | Poli Kulit | (9.0, 2.0) | Tujuan pengantaran obat |

---

## 11. Alur Kerja Sistem

Sistem bekerja dengan menerima instruksi pengantaran dari apoteker melalui terminal, kemudian memproses tujuan pengantaran menggunakan controller. Robot bergerak berdasarkan koordinat tujuan dan mengirimkan pembaruan status perjalanan kepada monitor perawat.

```mermaid
flowchart TD
    A[Robot standby di Apotek] --> B[Apoteker memasukkan tujuan dan label obat]
    B --> C[Controller menerima perintah]
    C --> D[Menyusun antrean pengantaran]
    D --> E[Menghitung arah dan jarak menuju tujuan]
    E --> F[Robot bergerak menuju poli]
    F --> G[Robot tiba di poli tujuan]
    G --> H[Berhenti selama 2 detik]
    H --> I{Masih ada poli tujuan?}
    I -->|Ya| E
    I -->|Tidak| J[Robot kembali ke Apotek]
    J --> A
```

Selama proses pengantaran berlangsung, monitor_node menerima informasi mengenai status keberangkatan, tujuan pengantaran, kedatangan robot, dan perjalanan kembali menuju Apotek.

---

## 12. Skenario dan Hasil Pengujian

Pengujian dilakukan untuk mengevaluasi kemampuan sistem dalam menerima instruksi, mengatur antrean pengantaran, menggerakkan robot menuju koordinat tujuan, serta menampilkan status perjalanan melalui monitor_node.

| No. | Input | Rute Pengantaran yang Diharapkan |
| :---: | :---: | :--- |
| 1 | `1,3` | Apotek → Poli Anak → Poli Mata → Apotek |
| 2 | `4,3` | Apotek → Poli Kulit → Poli Mata → Apotek |
| 3 | `2,1` | Apotek → Poli Gigi → Poli Anak → Apotek |
| 4 | `3,4` | Apotek → Poli Mata → Poli Kulit → Apotek |

Berdasarkan dokumentasi hasil simulasi, sistem dapat menerima instruksi pengantaran dengan beberapa tujuan secara berurutan. Controller memproses antrean tujuan, menghasilkan perintah gerak robot, dan mengirimkan informasi status perjalanan melalui komunikasi antarnode ROS 2.


## Pengujian Fungsional Sistem

Pengujian fungsional dilakukan untuk mengetahui apakah setiap komponen dalam Smart Hospital Delivery System telah menjalankan fungsi sesuai dengan rancangan. Pengujian mencakup komunikasi antarnode, penerimaan instruksi, navigasi robot, pengelolaan antrean, serta pemantauan status perjalanan.

| No. | Komponen/Fitur | Skenario Pengujian | Hasil yang Diharapkan |
|---|---|---|---|
| 1 | Apoteker Node | Memasukkan kode poli melalui terminal | Sistem menerima input dan mengubah kode menjadi nama poli |
| 2 | Pengiriman Permintaan | Mengirimkan tujuan dan label obat | Controller menerima informasi pengantaran |
| 3 | Controller Node | Memproses satu tujuan pengantaran | Robot bergerak menuju koordinat poli |
| 4 | Multi-Route | Memasukkan beberapa tujuan sekaligus | Robot mengunjungi poli sesuai urutan antrean |
| 5 | Navigasi Robot | Mengarahkan robot menuju koordinat tujuan | Robot bergerak berdasarkan perhitungan jarak dan sudut |
| 6 | Waktu Tunggu | Robot mencapai poli tujuan | Robot berhenti selama dua detik |
| 7 | Kembali ke Apotek | Menyelesaikan seluruh tujuan pengantaran | Robot kembali menuju koordinat apotek |
| 8 | Perintah STOP | Mengirimkan instruksi penghentian | Robot berhenti dan antrean pengantaran dihapus |
| 9 | Perintah PULANG | Mengirimkan instruksi kembali ke apotek | Robot membatalkan antrean sebelumnya dan menuju apotek |
| 10 | Monitor Node | Memantau status perjalanan robot | Informasi status ditampilkan pada terminal perawat |

### Hasil Pengujian

Berdasarkan skenario pengujian yang dilakukan, sistem dikembangkan untuk menjalankan proses pengantaran obat dari apotek menuju beberapa poli secara berurutan. Pengujian rute multi-poli menunjukkan bahwa controller dapat memproses tujuan berdasarkan antrean yang diterima dari apoteker. Selain itu, komunikasi status melalui topic `/status_robot_obat` memungkinkan aktivitas perjalanan robot ditampilkan pada terminal monitor.

Pengujian setiap fitur perlu didukung oleh tangkapan layar terminal dan simulasi agar hasilnya dapat diverifikasi. Status keberhasilan masing-masing fitur ditentukan berdasarkan hasil pengujian aktual.


## Analisis Hasil Pengujian

Berdasarkan implementasi dan dokumentasi simulasi yang dilakukan, Smart Hospital Delivery System menunjukkan penerapan komunikasi antarnode ROS 2 dalam proses pengendalian robot pengantar obat. Analisis dilakukan terhadap beberapa aspek utama sistem sebagai berikut.

### A. Analisis Komunikasi Antarnode

Komunikasi antarnode berjalan melalui mekanisme Publisher–Subscriber. Apoteker mengirimkan permintaan pengantaran melalui topic `/permintaan_obat`, kemudian controller menerima dan memproses informasi tersebut. Selanjutnya, controller mengirimkan perintah gerak melalui `/turtle1/cmd_vel` dan informasi status melalui `/status_robot_obat`.

Pembagian fungsi tersebut memungkinkan proses pemberian instruksi, pengendalian gerakan, dan pemantauan status dilakukan melalui node yang berbeda.

### B. Analisis Navigasi Robot

Navigasi robot dilakukan menggunakan metode dead reckoning. Controller memperkirakan posisi robot berdasarkan nilai kecepatan linear, kecepatan angular, dan selang waktu pergerakan. Perhitungan jarak menggunakan fungsi `math.hypot`, sedangkan perhitungan arah menggunakan `math.atan2`.

Metode ini memungkinkan robot bergerak menuju koordinat poli yang telah ditentukan tanpa menggunakan pembacaan posisi aktual dari simulator. Namun, karena posisi diperoleh melalui estimasi matematis, kesalahan perhitungan dapat terakumulasi selama robot bergerak.

### C. Analisis Pengelolaan Antrean

Sistem menggunakan struktur data `deque` untuk mengatur tujuan pengantaran berdasarkan prinsip FIFO (*First In, First Out*). Dengan mekanisme tersebut, robot mengunjungi poli sesuai urutan instruksi yang diberikan oleh apoteker.

Setelah seluruh tujuan pengantaran diproses, controller menambahkan apotek sebagai tujuan terakhir sehingga robot dapat kembali ke lokasi awal.

### D. Analisis Pemantauan Status

Monitor Node menerima informasi dari controller melalui topic `/status_robot_obat`. Informasi yang ditampilkan berupa kondisi robot saat standby, proses perjalanan menuju poli, kedatangan di lokasi tujuan, waktu tunggu, serta perjalanan kembali ke apotek.

Fitur ini memberikan gambaran aktivitas robot kepada perawat tanpa harus mengendalikan pergerakan robot secara langsung.

### E. Evaluasi Keseluruhan

Secara keseluruhan, sistem telah dirancang untuk mengintegrasikan komunikasi ROS 2, pengelolaan antrean, navigasi otomatis, dan pemantauan perjalanan robot dalam satu simulasi. Penggunaan TurtleSim membantu memvisualisasikan proses pengantaran obat, sedangkan pembagian node membuat struktur program lebih terorganisasi.

Meskipun demikian, penggunaan metode dead reckoning dan koordinat tetap masih menjadi keterbatasan yang perlu diperhatikan dalam pengembangan sistem lebih lanjut.

---

## 13. Relevansi dalam Bidang Robotika Medis

Smart Hospital Delivery System merupakan representasi awal pemanfaatan teknologi robotika dalam mendukung aktivitas operasional di lingkungan rumah sakit.

Penerapan konsep robot pengantar obat otomatis berpotensi memberikan beberapa manfaat, antara lain:

- Mendukung efisiensi distribusi obat dari apotek menuju unit pelayanan kesehatan.
- Mengurangi pekerjaan berulang yang dilakukan secara manual oleh tenaga kesehatan.
- Mendukung pemantauan aktivitas distribusi obat secara real-time.
- Mengurangi kebutuhan kontak fisik langsung dalam proses distribusi obat.
- Menjadi dasar pengembangan sistem otomasi logistik pada fasilitas pelayanan kesehatan.

---

## 14. Keterbatasan Sistem

Sistem yang dikembangkan masih memiliki beberapa keterbatasan, yaitu:

- Sistem masih berada pada tahap simulasi menggunakan TurtleSim dan belum diimplementasikan pada robot fisik.
- Navigasi menggunakan metode dead reckoning tanpa umpan balik posisi aktual sehingga berpotensi mengalami akumulasi kesalahan estimasi posisi.
- Sistem belum dilengkapi dengan sensor pendeteksi dan penghindar rintangan.
- Lokasi tujuan pengantaran masih menggunakan koordinat tetap.
- Antarmuka pengoperasian masih menggunakan terminal Command Prompt.
- Proses serah terima obat masih berupa simulasi dan belum memiliki mekanisme verifikasi penerimaan obat secara fisik.

---

## 15. Rencana Pengembangan Selanjutnya

Pengembangan sistem pada tahap berikutnya dapat dilakukan melalui:

- Implementasi sistem pada robot bergerak secara fisik.
- Integrasi sensor untuk mendeteksi dan menghindari rintangan.
- Pengembangan navigasi berbasis umpan balik posisi robot.
- Pengembangan Graphical User Interface (GUI) untuk apoteker dan perawat.
- Integrasi sistem identifikasi paket obat dan verifikasi penerimaan.
- Pengembangan sistem navigasi yang mampu beradaptasi terhadap kondisi lingkungan rumah sakit.

---

## 16. Kesimpulan

Smart Hospital Delivery System merupakan simulasi robot pengantar obat otomatis yang dikembangkan menggunakan ROS 2 dan TurtleSim sebagai penerapan teknologi robotika dalam bidang medis.

Sistem mengintegrasikan komunikasi Publisher–Subscriber, pengelolaan antrean pengantaran multi-poli, navigasi otomatis menggunakan metode dead reckoning, serta pemantauan status perjalanan robot secara real-time.

Pengembangan proyek ini memberikan pemahaman mengenai implementasi komunikasi antarnode, sistem kendali robot, dan penerapan navigasi otomatis. Meskipun masih berada pada tahap simulasi, sistem ini dapat menjadi dasar pengembangan robot pengantar obat untuk mendukung kegiatan logistik di lingkungan rumah sakit.

---

## Referensi

1. Open Robotics. (2026). *ROS 2 Documentation*. https://docs.ros.org/

2. Open Robotics. (2026). *Understanding Nodes*. ROS 2 Documentation. https://docs.ros.org/en/rolling/Concepts/Basic/About-Nodes.html

3. Open Robotics. (2026). *Understanding Topics*. ROS 2 Documentation. https://docs.ros.org/en/rolling/Concepts/Basic/About-Topics.html

4. Open Robotics. (2026). *Writing a Simple Publisher and Subscriber (Python)*. ROS 2 Documentation. https://docs.ros.org/en/rolling/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html

5. Open Robotics. (2026). *Turtlesim*. ROS 2 Documentation. https://docs.ros.org/en/rolling/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html

6. Python Software Foundation. (2026). *Python 3 Documentation*. https://docs.python.org/3/

7. Python Software Foundation. (2026). *collections — Container Datatypes*. https://docs.python.org/3/library/collections.html

8. Python Software Foundation. (2026). *math — Mathematical Functions*. https://docs.python.org/3/library/math.html
