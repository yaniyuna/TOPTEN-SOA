_packages_db = {
    1: {"id": 1, "name": "Ubud Cultural Tour", "description": "A full-day tour exploring the cultural heart of Bali.", "price": 50.0, "quota": 10},
    2: {"id": 2, "name": "Nusa Penida Adventure", "description": "Explore the stunning cliffs and beaches of Nusa Penida.", "price": 75.0, "quota": 8},
}

class PackageRepository:
    @staticmethod
    def fetch_all():
        return list(_packages_db.values())

    @staticmethod
    def fetch_by_id(package_id):
        return _packages_db.get(package_id)