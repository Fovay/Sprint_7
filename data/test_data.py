class OrderTestData:
    ORDER_DATA = {
        "firstName": "Ivan",
        "lastName": "Ivanov",
        "address": "Moscow, Red Square, 1",
        "metroStation": 4,
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": "2024-12-31",
        "comment": "Test order"}
    
    COLOR_PARAMS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []]

class ResponseMessages:
    COURIER_CREATED = {"ok": True}
    COURIER_DELETED = {"ok": True}
    ORDER_ACCEPTED = {"ok": True}
    
    LOGIN_ALREADY_USED = "Этот логин уже используется"
    NOT_ENOUGH_DATA_FOR_CREATE = "Недостаточно данных для создания учетной записи"
    NOT_ENOUGH_DATA_FOR_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"