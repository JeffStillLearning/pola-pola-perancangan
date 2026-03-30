"""
Sistem Manajemen Perpustakaan
Menggunakan 4 Creational Design Pattern: Singleton, Factory Method, Abstract Factory, dan Builder
"""

from abc import ABC, abstractmethod
from typing import Optional


# ===== SINGLETON =====
# Singleton adalah design pattern yang memastikan hanya ada SATU instance
# dari sebuah class yang dibuat, dan menyediakan akses global ke instance tersebut.
# Dalam kasus ini, LibraryDatabase hanya boleh memiliki satu instance agar
# semua bagian aplikasi mengakses database yang sama.

class LibraryDatabase:
    """
    Singleton class untuk database perpustakaan.
    Hanya mengizinkan satu instance yang dibuat.
    """
    # Variabel class-level untuk menyimpan satu-satunya instance
    _instance: Optional["LibraryDatabase"] = None

    def __new__(cls) -> "LibraryDatabase":
        """
        Override method __new__ untuk mengontrol pembuatan instance.
        - Jika _instance belum ada, buat instance baru menggunakan super().__new__()
        - Jika sudah ada, kembalikan instance yang sudah ada
        - Ini adalah kunci dari pattern Singleton
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        """
        Override method __init__ untuk mencegah inisialisasi berulang.
        - Flag _initialized memastikan __init__ hanya berjalan sekali
        - Jika sudah diinisialisasi, method langsung return tanpa melakukan apa-apa
        - Ini mencegah data di-reset saat instance yang sama diakses kembali
        """
        if self._initialized:
            return
        self._initialized = True
        self._books: list = []      # Menyimpan semua buku
        self._users: list = []      # Menyimpan semua pengguna
        self._loans: list = []      # Menyimpan semua transaksi peminjaman

    @classmethod
    def get_instance(cls) -> "LibraryDatabase":
        """
        Method class-level untuk mengakses instance Singleton.
        - Memanggil cls() yang akan memicu __new__ dan __init__
        - Karena __new__ sudah mengontrol pembuatan instance,
          method ini akan selalu mengembalikan instance yang sama
        """
        return cls()

    def add_book(self, book: "Book") -> None:
        """Menambahkan buku ke database."""
        self._books.append(book)

    def add_user(self, user: "User") -> None:
        """Menambahkan pengguna ke database."""
        self._users.append(user)

    def add_loan(self, loan: "Loan") -> None:
        """Menambahkan transaksi peminjaman ke database."""
        self._loans.append(loan)

    def get_books(self) -> list:
        """Mengambil semua buku dari database."""
        return self._books

    def get_users(self) -> list:
        """Mengambil semua pengguna dari database."""
        return self._users

    def get_loans(self) -> list:
        """Mengambil semua transaksi peminjaman dari database."""
        return self._loans


# ===== FACTORY METHOD =====
# Factory Method adalah design pattern yang menyediakan interface untuk membuat
# objek dalam superclass, tetapi membiarkan subclass menentukan tipe objek apa
# yang dibuat. Dalam kasus ini, BookFactory adalah superclass yang mendefinisikan
# method create_book(), sedangkan subclass (PhysicalBookFactory, EBookFactory,
# ReferenceBookFactory) menentukan implementasi konkret untuk membuat tipe buku tertentu.

class Book(ABC):
    """
    Abstract class untuk Buku.
    Berfungsi sebagai base class untuk semua tipe buku.
    Menggunakan ABC (Abstract Base Class) untuk memaksa subclass mengimplementasikan
    method abstract.
    """

    def __init__(self, isbn: str, title: str, author: str, category: str) -> None:
        # Atribut umum yang dimiliki semua buku
        self.isbn = isbn
        self.title = title
        self.author = author
        self.category = category

    @abstractmethod
    def get_book_type(self) -> str:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan tipe buku (misal: "Physical Book", "E-Book", dll).
        """
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Memeriksa apakah buku tersedia untuk dipinjam.
        Logika ketersediaan berbeda untuk setiap tipe buku.
        """
        pass

    def __str__(self) -> str:
        """
        Override method __str__ untuk representasi string yang mudah dibaca.
        Memanggil get_book_type() yang akan berbeda tergantung subclass.
        """
        return f"[{self.get_book_type()}] {self.title} oleh {self.author}"


class PhysicalBook(Book):
    """
    Concrete class untuk Buku Fisik.
    Memiliki atribut tambahan yaitu stock untuk melacak ketersediaan.
    """

    def __init__(self, isbn: str, title: str, author: str, category: str, stock: int) -> None:
        # Memanggil constructor parent class untuk atribut umum
        super().__init__(isbn, title, author, category)
        self.stock = stock  # Jumlah stok buku fisik

    def get_book_type(self) -> str:
        """Implementasi method abstract: mengembalikan tipe 'Physical Book'."""
        return "Physical Book"

    def is_available(self) -> bool:
        """
        Implementasi method abstract: buku fisik tersedia jika stock > 0.
        Ini adalah logika spesifik untuk PhysicalBook.
        """
        return self.stock > 0


class EBook(Book):
    """
    Concrete class untuk Buku Elektronik (E-Book).
    Memiliki atribut tambahan yaitu download_url untuk akses digital.
    """

    def __init__(self, isbn: str, title: str, author: str, category: str, download_url: str) -> None:
        # Memanggil constructor parent class untuk atribut umum
        super().__init__(isbn, title, author, category)
        self.download_url = download_url  # URL untuk mendownload e-book

    def get_book_type(self) -> str:
        """Implementasi method abstract: mengembalikan tipe 'E-Book'."""
        return "E-Book"

    def is_available(self) -> bool:
        """
        Implementasi method abstract: E-Book SELALU tersedia.
        Karena bersifat digital, tidak ada batasan stok.
        """
        return True


class ReferenceBook(Book):
    """
    Concrete class untuk Buku Referensi.
    Buku referensi hanya boleh dibaca di tempat, tidak bisa dipinjam.
    """

    def get_book_type(self) -> str:
        """Implementasi method abstract: mengembalikan tipe 'Reference Book'."""
        return "Reference Book"

    def is_available(self) -> bool:
        """
        Implementasi method abstract: ReferenceBook TIDAK PERNAH tersedia untuk dipinjam.
        Buku ini hanya untuk dibaca di perpustakaan.
        """
        return False


class BookFactory(ABC):
    """
    Abstract Factory untuk membuat Book.
    Mendefinisikan interface untuk membuat buku tanpa menentukan kelas konkritnya.
    Pattern ini memungkinkan pembuatan objek buku secara polymorphic.
    """

    @abstractmethod
    def create_book(self, isbn: str, title: str, author: str, category: str) -> Book:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Setiap subclass akan menentukan tipe buku apa yang dibuat.
        """
        pass

    def order_book(self, isbn: str, title: str, author: str, category: str) -> Book:
        """
        Template Method yang menggunakan create_book().
        - Memanggil create_book() yang implementasinya ada di subclass
        - Mencetak log pemesanan
        - Mengembalikan buku yang dibuat
        Ini menunjukkan bagaimana Factory Method bekerja: superclass
        mendelegasikan pembuatan objek ke subclass.
        """
        book = self.create_book(isbn, title, author, category)
        print(f"[BookFactory] Memesan buku: {title} ({book.get_book_type()})")
        return book


class PhysicalBookFactory(BookFactory):
    """
    Concrete Factory untuk PhysicalBook.
    Factory ini khusus membuat PhysicalBook dengan stok default.
    """

    def __init__(self, default_stock: int = 5) -> None:
        # Menyimpan stok default yang akan digunakan untuk semua buku yang dibuat
        self.default_stock = default_stock

    def create_book(self, isbn: str, title: str, author: str, category: str) -> PhysicalBook:
        """
        Implementasi create_book: membuat PhysicalBook dengan stok default.
        Ini adalah inti dari Factory Method - subclass yang menentukan objek apa yang dibuat.
        """
        return PhysicalBook(isbn, title, author, category, self.default_stock)


class EBookFactory(BookFactory):
    """
    Concrete Factory untuk EBook.
    Factory ini khusus membuat EBook dengan URL download yang dihasilkan otomatis.
    """

    def __init__(self, base_url: str = "https://library.example.com/ebooks/") -> None:
        # URL dasar yang akan digabung dengan ISBN untuk membuat URL download lengkap
        self.base_url = base_url

    def create_book(self, isbn: str, title: str, author: str, category: str) -> EBook:
        """
        Implementasi create_book: membuat EBook dengan URL download yang dibangun dari base_url + ISBN.
        Pola ini menunjukkan bagaimana factory dapat menambahkan logika khusus saat membuat objek.
        """
        download_url = f"{self.base_url}{isbn}"
        return EBook(isbn, title, author, category, download_url)


class ReferenceBookFactory(BookFactory):
    """
    Concrete Factory untuk ReferenceBook.
    Factory ini khusus membuat ReferenceBook tanpa parameter tambahan.
    """

    def create_book(self, isbn: str, title: str, author: str, category: str) -> ReferenceBook:
        """
        Implementasi create_book: membuat ReferenceBook secara langsung.
        ReferenceBook tidak memerlukan parameter tambahan seperti stock atau download_url.
        """
        return ReferenceBook(isbn, title, author, category)


# ===== ABSTRACT FACTORY =====
# Abstract Factory adalah design pattern yang menyediakan interface untuk membuat
# KELUARGA objek yang terkait atau saling bergantung tanpa menentukan kelas konkret mereka.
# Berbeda dengan Factory Method yang membuat SATU jenis objek, Abstract Factory membuat
# BEBERAPA jenis objek yang terkait (dalam kasus ini: User DAN MembershipCard).
# Setiap factory (StudentFactory, TeacherFactory) menghasilkan sepasang objek yang konsisten.

class User(ABC):
    """
    Abstract class untuk Pengguna.
    Berfungsi sebagai base class untuk semua tipe pengguna perpustakaan.
    """

    def __init__(self, user_id: str, name: str) -> None:
        # Atribut umum yang dimiliki semua pengguna
        self.user_id = user_id
        self.name = name

    @abstractmethod
    def get_user_type(self) -> str:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan tipe pengguna (misal: "Student", "Teacher").
        """
        pass

    @abstractmethod
    def get_max_loan_books(self) -> int:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan jumlah maksimal buku yang boleh dipinjam oleh pengguna ini.
        Berbeda untuk setiap tipe pengguna.
        """
        pass

    @abstractmethod
    def get_max_loan_days(self) -> int:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan jumlah maksimal hari peminjaman untuk pengguna ini.
        Berbeda untuk setiap tipe pengguna.
        """
        pass

    def __str__(self) -> str:
        """
        Override method __str__ untuk representasi string yang mudah dibaca.
        Memanggil get_user_type() yang akan berbeda tergantung subclass.
        """
        return f"[{self.get_user_type()}] {self.name} (ID: {self.user_id})"


class MembershipCard(ABC):
    """
    Abstract class untuk Kartu Anggota.
    Abstract Factory pattern ini membuat pasangan objek: User dan MembershipCard.
    Setiap tipe pengguna memiliki kartu anggota dengan hak istimewa berbeda.
    """

    @abstractmethod
    def get_card_number(self) -> str:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan nomor kartu anggota.
        """
        pass

    @abstractmethod
    def get_membership_type(self) -> str:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan tipe keanggotaan (misal: "Student", "Teacher").
        """
        pass

    @abstractmethod
    def get_privileges(self) -> str:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Mengembalikan hak istimewa yang dimiliki berdasarkan tipe keanggotaan.
        """
        pass


class Student(User):
    """
    Concrete class untuk Pengguna tipe Mahasiswa.
    Implementasi User dengan hak peminjaman terbatas.
    """

    def get_user_type(self) -> str:
        """Mengembalikan tipe pengguna: Student."""
        return "Student"

    def get_max_loan_books(self) -> int:
        """Mahasiswa boleh meminjam maksimal 3 buku."""
        return 3

    def get_max_loan_days(self) -> int:
        """Mahasiswa boleh meminjam maksimal 7 hari."""
        return 7


class StudentCard(MembershipCard):
    """
    Concrete class untuk Kartu Anggota Mahasiswa.
    Pasangan dari Student, membentuk keluarga objek 'Student'.
    """

    def __init__(self, card_number: str) -> None:
        # Menyimpan nomor kartu (atribut underscore menandakan protected/private)
        self._card_number = card_number

    def get_card_number(self) -> str:
        """Mengembalikan nomor kartu anggota."""
        return self._card_number

    def get_membership_type(self) -> str:
        """Mengembalikan tipe keanggotaan: Student."""
        return "Student"

    def get_privileges(self) -> str:
        """
        Mengembalikan hak istimewa mahasiswa.
        Sesuai dengan limitasi di Student class (3 buku, 7 hari).
        """
        return "Maks 3 buku, 7 hari"


class Teacher(User):
    """
    Concrete class untuk Pengguna tipe Dosen.
    Implementasi User dengan hak peminjaman lebih besar daripada mahasiswa.
    """

    def get_user_type(self) -> str:
        """Mengembalikan tipe pengguna: Teacher."""
        return "Teacher"

    def get_max_loan_books(self) -> int:
        """Dosen boleh meminjam maksimal 10 buku."""
        return 10

    def get_max_loan_days(self) -> int:
        """Dosen boleh meminjam maksimal 30 hari."""
        return 30


class TeacherCard(MembershipCard):
    """
    Concrete class untuk Kartu Anggota Dosen.
    Pasangan dari Teacher, membentuk keluarga objek 'Teacher'.
    """

    def __init__(self, card_number: str) -> None:
        # Menyimpan nomor kartu (atribut underscore menandakan protected/private)
        self._card_number = card_number

    def get_card_number(self) -> str:
        """Mengembalikan nomor kartu anggota."""
        return self._card_number

    def get_membership_type(self) -> str:
        """Mengembalikan tipe keanggotaan: Teacher."""
        return "Teacher"

    def get_privileges(self) -> str:
        """
        Mengembalikan hak istimewa dosen.
        Sesuai dengan limitasi di Teacher class (10 buku, 30 hari).
        """
        return "Maks 10 buku, 30 hari"


class UserFactory(ABC):
    """
    Abstract Factory untuk membuat User dan MembershipCard.
    Pattern ini memastikan bahwa User dan MembershipCard yang dibuat adalah konsisten
    (Student dengan StudentCard, Teacher dengan TeacherCard).
    """

    @abstractmethod
    def create_user(self, user_id: str, name: str) -> User:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Membuat objek User dari tipe yang sesuai.
        """
        pass

    @abstractmethod
    def create_membership_card(self, card_number: str) -> MembershipCard:
        """
        Method abstract yang WAJIB diimplementasikan oleh subclass.
        Membuat objek MembershipCard dari tipe yang sesuai.
        Ini menunjukkan ciri khas Abstract Factory: membuat KELUARGA objek terkait.
        """
        pass


class StudentFactory(UserFactory):
    """
    Concrete Factory untuk Student dan StudentCard.
    Factory ini menghasilkan pasangan objek: Student + StudentCard.
    """

    def create_user(self, user_id: str, name: str) -> Student:
        """Membuat objek Student dengan user_id dan name yang diberikan."""
        return Student(user_id, name)

    def create_membership_card(self, card_number: str) -> StudentCard:
        """Membuat objek StudentCard dengan card_number yang diberikan."""
        return StudentCard(card_number)


class TeacherFactory(UserFactory):
    """
    Concrete Factory untuk Teacher dan TeacherCard.
    Factory ini menghasilkan pasangan objek: Teacher + TeacherCard.
    """

    def create_user(self, user_id: str, name: str) -> Teacher:
        """Membuat objek Teacher dengan user_id dan name yang diberikan."""
        return Teacher(user_id, name)

    def create_membership_card(self, card_number: str) -> TeacherCard:
        """Membuat objek TeacherCard dengan card_number yang diberikan."""
        return TeacherCard(card_number)


# ===== BUILDER =====
# Builder adalah design pattern yang memungkinkan pembuatan objek kompleks
# langkah demi langkah, memisahkan konstruksi objek dari representasinya.
# Pattern ini berguna ketika objek memiliki BANYAK parameter opsional atau
# ketika kita ingin menggunakan fluent interface (method chaining) untuk
# membuat kode lebih mudah dibaca. LoanBuilder memungkinkan pembuatan Loan
# dengan parameter yang fleksibel tanpa perlu constructor dengan banyak argumen.

class Loan:
    """
    Class untuk Transaksi Peminjaman.
    Objek kompleks dengan banyak atribut, beberapa di antaranya opsional.
    """

    def __init__(
        self,
        loan_id: str,
        user: User,
        book: Book,
        borrow_date: str = "-",
        return_date: str = "-",
        status: str = "AKTIF",
        fine: float = 0.0,
        notes: str = ""
    ) -> None:
        # Parameter wajib: loan_id, user, book
        self.loan_id = loan_id
        self.user = user
        self.book = book
        # Parameter opsional dengan default value
        self.borrow_date = borrow_date
        self.return_date = return_date
        self.status = status
        self.fine = fine
        self.notes = notes

    def __str__(self) -> str:
        """
        Override method __str__ untuk menampilkan detail transaksi
        dalam format yang mudah dibaca (multi-line).
        """
        details = [
            "=" * 50,
            f"TRANSAKSI PEMINJAMAN: {self.loan_id}",
            "=" * 50,
            f"Pengguna    : {self.user}",
            f"Buku        : {self.book}",
            f"Tgl Pinjam  : {self.borrow_date}",
            f"Tgl Kembali : {self.return_date}",
            f"Status      : {self.status}",
            f"Denda       : Rp {self.fine:,.0f}",
            f"Catatan     : {self.notes if self.notes else '-'}",
            "=" * 50
        ]
        return "\n".join(details)


class LoanBuilder:
    """
    Builder untuk membuat objek Loan.
    Menggunakan pattern Builder untuk memudahkan pembuatan Loan dengan
    berbagai kombinasi parameter opsional.
    
    Keuntungan menggunakan Builder:
    1. Kode lebih mudah dibaca (fluent interface dengan method chaining)
    2. Tidak perlu constructor dengan banyak parameter
    3. Parameter opsional bisa di-set sesuai kebutuhan
    4. Step-by-step construction: bisa set parameter satu per satu
    """

    def __init__(self, loan_id: str, user: User, book: Book) -> None:
        """
        Constructor LoanBuilder dengan parameter wajib.
        Parameter opsional diinisialisasi dengan nilai default.
        """
        # Parameter wajib yang harus diberikan saat membuat builder
        self._loan_id = loan_id
        self._user = user
        self._book = book
        # Parameter opsional dengan nilai default
        self._borrow_date: str = "-"
        self._return_date: str = "-"
        self._status: str = "AKTIF"
        self._fine: float = 0.0
        self._notes: str = ""

    def set_borrow_date(self, borrow_date: str) -> "LoanBuilder":
        """
        Mengatur tanggal peminjaman.
        Mengembalikan self untuk memungkinkan method chaining.
        """
        self._borrow_date = borrow_date
        return self

    def set_return_date(self, return_date: str) -> "LoanBuilder":
        """
        Mengatur tanggal pengembalian.
        Mengembalikan self untuk memungkinkan method chaining.
        """
        self._return_date = return_date
        return self

    def set_status(self, status: str) -> "LoanBuilder":
        """
        Mengatur status peminjaman.
        Mengembalikan self untuk memungkinkan method chaining.
        """
        self._status = status
        return self

    def set_fine(self, fine: float) -> "LoanBuilder":
        """
        Mengatur denda.
        Mengembalikan self untuk memungkinkan method chaining.
        """
        self._fine = fine
        return self

    def set_notes(self, notes: str) -> "LoanBuilder":
        """
        Mengatur catatan tambahan.
        Mengembalikan self untuk memungkinkan method chaining.
        """
        self._notes = notes
        return self

    def build(self) -> Loan:
        """
        Method final yang membangun dan mengembalikan objek Loan.
        Setelah semua parameter di-set, panggil build() untuk membuat objek Loan.
        Ini adalah langkah terakhir dalam proses Builder pattern.
        """
        return Loan(
            loan_id=self._loan_id,
            user=self._user,
            book=self._book,
            borrow_date=self._borrow_date,
            return_date=self._return_date,
            status=self._status,
            fine=self._fine,
            notes=self._notes
        )


# ===== MAIN / TESTING =====
# Bagian main berfungsi sebagai demonstrasi dan testing untuk semua design pattern
# yang telah diimplementasikan. Setiap bagian menunjukkan cara penggunaan dan
# memverifikasi bahwa pattern bekerja dengan benar.

def main() -> None:
    """
    Fungsi utama untuk mensimulasikan skenario perpustakaan.
    Mendemonstrasikan penggunaan keempat design pattern:
    1. Singleton - LibraryDatabase
    2. Factory Method - BookFactory dan subclassnya
    3. Abstract Factory - UserFactory dan subclassnya
    4. Builder - LoanBuilder
    """

    print("=" * 60)
    print("SISTEM MANAJEMEN PERPUSTAKAAN")
    print("=" * 60)
    print()

    # ========================================================================
    # 1. DEMONSTRASI SINGLETON PATTERN
    # ========================================================================
    # Singleton memastikan hanya ada SATU instance LibraryDatabase.
    # Kita akan membuktikan bahwa db1 dan db2 adalah objek yang sama.
    # ========================================================================
    print("[1] MENGAMBIL INSTANCE LIBRARY DATABASE (SINGLETON)")
    print("-" * 60)
    # Memanggil get_instance() dua kali - seharusnya mengembalikan instance yang sama
    db1 = LibraryDatabase.get_instance()
    db2 = LibraryDatabase.get_instance()
    # id() mengembalikan identitas objek - jika sama, berarti instance tunggal
    print(f"Instance 1: {id(db1)}")
    print(f"Instance 2: {id(db2)}")
    # Operator 'is' memeriksa apakah kedua variabel merujuk ke objek yang sama
    print(f"Apakah sama? {db1 is db2}")
    print()

    # ========================================================================
    # 2. DEMONSTRASI FACTORY METHOD PATTERN
    # ========================================================================
    # Factory Method memungkinkan pembuatan objek Book tanpa mengetahui
    # kelas konkritnya. Setiap factory membuat tipe buku yang berbeda.
    # ========================================================================
    print("[2] MEMBUAT BUKU MENGGUNAKAN FACTORY METHOD")
    print("-" * 60)

    # Membuat factory untuk setiap tipe buku
    # PhysicalBookFactory dengan stok default 10
    physical_factory = PhysicalBookFactory(default_stock=10)
    # EBookFactory dengan base URL untuk download
    ebook_factory = EBookFactory(base_url="https://library.example.com/ebooks/")
    # ReferenceBookFactory tanpa parameter tambahan
    reference_factory = ReferenceBookFactory()

    # order_book() adalah template method yang memanggil create_book()
    # Polymorphism: semua factory memiliki interface yang sama
    book1 = physical_factory.order_book("ISBN001", "Python Programming", "John Smith", "Technology")
    book2 = ebook_factory.order_book("ISBN002", "Data Science Handbook", "Jane Doe", "Technology")
    book3 = reference_factory.order_book("ISBN003", "Encyclopedia of Science", "Various Authors", "Reference")

    # Menambahkan buku ke database Singleton
    db1.add_book(book1)
    db1.add_book(book2)
    db1.add_book(book3)
    print()

    # ========================================================================
    # 3. DEMONSTRASI ABSTRACT FACTORY PATTERN
    # ========================================================================
    # Abstract Factory membuat KELUARGA objek terkait: User + MembershipCard.
    # StudentFactory membuat Student + StudentCard
    # TeacherFactory membuat Teacher + TeacherCard
    # ========================================================================
    print("[3] MEMBUAT PENGGUNA MENGGUNAKAN ABSTRACT FACTORY")
    print("-" * 60)

    # Membuat factory untuk setiap tipe pengguna
    student_factory = StudentFactory()
    teacher_factory = TeacherFactory()

    # StudentFactory menghasilkan pasangan Student + StudentCard
    student = student_factory.create_user("USR001", "Ahmad Rizki")
    student_card = student_factory.create_membership_card("CARD-S-001")

    # TeacherFactory menghasilkan pasangan Teacher + TeacherCard
    teacher = teacher_factory.create_user("USR002", "Dr. Siti Nurhaliza")
    teacher_card = teacher_factory.create_membership_card("CARD-T-001")

    # Menambahkan pengguna ke database Singleton
    db1.add_user(student)
    db1.add_user(teacher)

    # Menampilkan informasi pengguna dan kartu anggota
    print(f"Pengguna dibuat: {student}")
    print(f"Kartu Anggota: {student_card.get_card_number()} - {student_card.get_privileges()}")
    print()
    print(f"Pengguna dibuat: {teacher}")
    print(f"Kartu Anggota: {teacher_card.get_card_number()} - {teacher_card.get_privileges()}")
    print()

    # ========================================================================
    # 4. DEMONSTRASI BUILDER PATTERN
    # ========================================================================
    # Builder memungkinkan pembuatan objek Loan dengan method chaining.
    # Parameter opsional bisa di-set sesuai kebutuhan, tidak harus semua.
    # ========================================================================
    print("[4] MEMBUAT TRANSAKSI PEMINJAMAN MENGGUNAKAN BUILDER")
    print("-" * 60)

    # Loan 1: Mahasiswa meminjam buku fisik
    # Menggunakan method chaining untuk set parameter yang diperlukan saja
    loan1 = (LoanBuilder("LOAN001", student, book1)
             .set_borrow_date("2026-03-01")
             .set_status("AKTIF")
             .set_notes("Peminjaman pertama")
             .build())

    # Loan 2: Dosen meminjam e-book dengan status TERLAMBAT
    # Parameter lebih lengkap: ada return_date, fine, dan notes
    loan2 = (LoanBuilder("LOAN002", teacher, book2)
             .set_borrow_date("2026-02-15")
             .set_return_date("2026-03-01")
             .set_status("TERLAMBAT")
             .set_fine(5000.0)
             .set_notes("Terlambat mengembalikan")
             .build())

    # Menambahkan transaksi ke database Singleton
    db1.add_loan(loan1)
    db1.add_loan(loan2)

    # ========================================================================
    # 5. MENAMPILKAN SEMUA TRANSAKSI
    # ========================================================================
    print("[5] DETAIL SEMUA TRANSAKSI PEMINJAMAN")
    print("-" * 60)

    # Mengambil semua loan dari database dan menampilkannya
    for loan in db1.get_loans():
        print(loan)
        print()

    # ========================================================================
    # 6. VERIFIKASI SINGLETON
    # ========================================================================
    # Membuktikan bahwa semua cara mengakses Singleton menghasilkan
    # instance yang sama: melalui get_instance() dan constructor langsung
    # ========================================================================
    print("[6] VERIFIKASI SINGLETON")
    print("-" * 60)

    # Menciptakan instance dengan berbagai cara
    db3 = LibraryDatabase()           # Constructor langsung
    db4 = LibraryDatabase.get_instance()  # Melalui class method

    # Memeriksa apakah semua instance sama
    print(f"db1 is db2: {db1 is db2}")
    print(f"db1 is db3: {db1 is db3}")
    print(f"db1 is db4: {db1 is db4}")

    # Assert untuk membuktikan semua instance sama
    # Jika salah satu gagal, program akan raise AssertionError
    assert db1 is db2, "Singleton gagal: db1 dan db2 berbeda!"
    assert db1 is db3, "Singleton gagal: db1 dan db3 berbeda!"
    assert db1 is db4, "Singleton gagal: db1 dan db4 berbeda!"

    print()
    print("✓ Semua assert berhasil! Singleton terbukti bekerja dengan benar.")
    print()

    # ========================================================================
    # 7. RINGKASAN DATABASE
    # ========================================================================
    # Menampilkan ringkasan semua data yang telah ditambahkan ke database
    # ========================================================================
    print("[7] RINGKASAN DATABASE")
    print("-" * 60)
    print(f"Total Buku    : {len(db1.get_books())}")
    print(f"Total Pengguna: {len(db1.get_users())}")
    print(f"Total Peminjaman: {len(db1.get_loans())}")
    print()
    print("=" * 60)
    print("PROGRAM SELESAI")
    print("=" * 60)


if __name__ == "__main__":
    main()
