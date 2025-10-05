from datetime import date

# In-memory database
_bookings_db = {}
_next_booking_id = 1

class BookingRepository:
    @staticmethod
    def insert(customer_id, package_id, booking_date: date):
        global _next_booking_id
        new_booking = {
            "id": _next_booking_id,
            "customer_id": customer_id,
            "package_id": package_id,
            "booking_date": booking_date.isoformat(),
            "status": "confirmed" # asumsikan pembayaran berhasil
        }
        _bookings_db[_next_booking_id] = new_booking
        _next_booking_id += 1
        return new_booking

    @staticmethod
    def find_by_package_and_date(package_id, booking_date: date):
        return [
            b for b in _bookings_db.values() 
            if b['package_id'] == package_id and b['booking_date'] == booking_date.isoformat()
        ]