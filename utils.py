def tentukan_case(posisi, jumlah_data, ditemukan):
    if not ditemukan:
        return {
            "case": "Worst Case",
            "kompleksitas": "O(n)",
            "keterangan": (
                "Data tidak ditemukan sehingga seluruh data "
                "harus diperiksa."
            )
        }
    if posisi == 0:
        return {
            "case": "Best Case",
            "kompleksitas": "O(1)",
            "keterangan": (
                "Data duplikat ditemukan pada posisi pertama."
            )
        }
    if posisi == jumlah_data - 1:
        return {
            "case": "Worst Case",
            "kompleksitas": "O(n)",
            "keterangan": (
                "Data duplikat ditemukan pada posisi terakhir."
            )
        }
    return {
        "case": "Average Case",
        "kompleksitas": "O(n)",
        "keterangan": (
            "Data duplikat ditemukan setelah beberapa "
            "perbandingan."
        )
    }


def format_memori(bytes_value):
    return f"{bytes_value / 1024:.2f} KB"


def case_hash_set():
    return {
        "case": "Average Case",
        "kompleksitas": "O(1)",
        "keterangan": (
            "Pencarian data pada Hash Set rata-rata "
            "dapat dilakukan dalam waktu konstan."
        )
    }