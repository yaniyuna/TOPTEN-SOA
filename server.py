from spyne import Application, rpc, ServiceBase, Unicode, Integer, Iterable, ComplexModel, Date, Float, Boolean
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication

from repositories.package_repository import PackageRepository
from repositories.customer_repository import CustomerRepository
from repositories.booking_repository import BookingRepository
from repositories.availability_repository import AvailabilityRepository

# Mendefinisikan Model Data (Kontrak Standar)
class Package(ComplexModel):
    id = Integer
    name = Unicode
    description = Unicode
    price = Float
    quota = Integer

class BookingConfirmation(ComplexModel):
    booking_id = Integer
    customer_name = Unicode
    package_name = Unicode
    booking_date = Date
    status = Unicode
    message = Unicode

# Mendefinisikan Layanan dan Operasinya
class TOPTENTourSoapService(ServiceBase):
    @rpc(_returns=Iterable(Package))
    def get_all_packages(ctx):
        """Mengembalikan daftar semua paket tur yang tersedia."""
        packages = PackageRepository.fetch_all()
        for p in packages:
            yield Package(id=p['id'], name=p['name'], description=p['description'], price=p['price'], quota=p['quota'])

    @rpc(Integer, Date, _returns=Boolean)
    def check_package_availability(ctx, package_id, travel_date):
        """Memeriksa apakah sebuah paket tersedia pada tanggal tertentu."""
        return AvailabilityRepository.is_available(package_id, travel_date)

    @rpc(Unicode, Unicode, Unicode, Integer, Date, _returns=BookingConfirmation)
    def create_booking(ctx, customer_name, customer_email, customer_contact, package_id, travel_date):
        """
        Ini adalah implementasi dari 'Tour Booking Task Service'.
        Layanan ini mengorkestrasi beberapa langkah:
        1. Cek Ketersediaan
        2. Buat/Ambil Data Pelanggan
        3. Buat Catatan Booking
        4. (Simulasi) Kirim Notifikasi
        """
        # 1. Cek Ketersediaan
        if not AvailabilityRepository.is_available(package_id, travel_date):
            # ]return pesan error.
            return BookingConfirmation(message="Failed: Package not available on the selected date.")
        
        package = PackageRepository.fetch_by_id(package_id)
        if not package:
            return BookingConfirmation(message="Failed: Package not found.")

        # 2. Ambil atau Buat Pelanggan
        customer = CustomerRepository.get_or_create(customer_name, customer_email, customer_contact)
        
        # 3. Buat Catatan Pemesanan
        new_booking = BookingRepository.insert(customer['id'], package_id, travel_date)

        # 4. Simulasi Notifikasi dan Pembayaran
        print(f"INFO: Payment of ${package['price']} for booking ID {new_booking['id']} processed.")
        print(f"INFO: Confirmation notification sent to {customer['email']}.")

        return BookingConfirmation(
            booking_id=new_booking['id'],
            customer_name=customer['name'],
            package_name=package['name'],
            booking_date=travel_date,
            status=new_booking['status'],
            message="Booking created and confirmed successfully!"
        )

# --- Membuat Aplikasi SOAP ---
application = Application(
    [TOPTENTourSoapService],
    tns='topten.bali.tour.soap',
    in_protocol=Soap11(),
    out_protocol=Soap11()
)

if __name__ == "__main__":
    from wsgiref.simple_server import make_server
    wsgi_app = WsgiApplication(application)
    server = make_server("127.0.0.1", 8000, wsgi_app)
    print("SOAP service running on http://127.0.0.1:8000")
    print("WSDL available at http://127.0.0.1:8000/?wsdl")
    server.serve_forever()