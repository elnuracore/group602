class User:
    def __init__(self, name, is_admin=False):
        self.name = name
        self.is_admin = is_admin


# --------------------------------------------
# Декоратор, разрешающий доступ только админам
# --------------------------------------------
def admin_only(func):
    def wrapper(user, *args, **kwargs):
        if not isinstance(user, User):
            raise TypeError("Ожидался объект класса User")

        if not user.is_admin:
            raise PermissionError("Доступ запрещён! Только админ может выполнить эту операцию.")

        return func(user, *args, **kwargs)

    return wrapper


# --------------------------------------------
# Функция, доступная только администратору
# --------------------------------------------
@admin_only
def delete_database(user):
    print("База данных удалена!")
