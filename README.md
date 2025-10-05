# Gambaran umum
Disini repositori yang ada adalah dari sisi User yang hanya menghandle Create dan Read. Secara keseluruhan metode CRUD akan dihandle di bagian administrator dan bagian ini akan dilanjutkan di minggu selanjutnya. disini masih belum menerapkan Database dan masih dalam In-Memory db.

last edited by -Yani-

SOAP service running on http://127.0.0.1:8000
WSDL available at http://127.0.0.1:8000/?wsdl

# jalankan server
python server.py

# jalankan client
python client.py

# cara testing di postman:
1. http://127.0.0.1:8000/?wsdl gunakan metode GET
2. http://127.0.0.1:8000/get_all_packages gunakan metode POST

    # masukkan kode XML ini di tab Body(raw):

    <?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tns="topten.bali.tour.soap">
        <soap:Body>
            <tns:get_all_packages/>
        </soap:Body>
    </soap:Envelope>
 
3. http://127.0.0.1:8000/check_package_availability gunakan metode POST

    # masukkan kode XML ini di tab Body(raw):

    <?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tns="topten.bali.tour.soap">
        <soap:Body>
            <tns:check_package_availability>
                <tns:package_id>2</tns:package_id>
                <tns:travel_date>2025-12-25</tns:travel_date>
            </tns:check_package_availability>
        </soap:Body>
    </soap:Envelope>

4. http://127.0.0.1:8000/create_booking gunakan metode POST

    # masukkan kode XML ini di tab Body(raw):

    <?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tns="topten.bali.tour.soap">
        <soap:Body>
            <tns:create_booking>
                <tns:customer_name>Jane Doe</tns:customer_name>
                <tns:customer_email>jane.doe@example.com</tns:customer_email>
                <tns:customer_contact>081298765432</tns:customer_contact>
                <tns:package_id>1</tns:package_id>
                <tns:travel_date>2025-11-15</tns:travel_date>
            </tns:create_booking>
        </soap:Body>
    </soap:Envelope>


