from datetime import date
from .package_repository import PackageRepository
from .booking_repository import BookingRepository

class AvailabilityRepository:
    @staticmethod
    def is_available(package_id: int, travel_date: date) -> bool:
        package = PackageRepository.fetch_by_id(package_id)
        if not package:
            return False
        
        bookings_on_date = BookingRepository.find_by_package_and_date(package_id, travel_date)
        return len(bookings_on_date) < package['quota']