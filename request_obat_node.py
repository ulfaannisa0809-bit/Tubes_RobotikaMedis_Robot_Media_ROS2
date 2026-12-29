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