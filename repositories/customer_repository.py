# In-memory database
_customers_db = {}
_next_customer_id = 1

class CustomerRepository:
    @staticmethod
    def get_or_create(name, email, contact):
        global _next_customer_id
        for customer in _customers_db.values():
            if customer['email'] == email:
                return customer
        
        new_customer = {"id": _next_customer_id, "name": name, "email": email, "contact": contact}
        _customers_db[_next_customer_id] = new_customer
        _next_customer_id += 1
        return new_customer