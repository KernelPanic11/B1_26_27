import os

class Config:
    DATABASE = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        "instance",
        "database.sqlite"
    )









# # MySQL
# class Config:
#     MYSQL_HOST = "localhost"
#     MYSQL_USER = "root"
#     MYSQL_PASSWORD = "mon_mot_de_passe"
#     MYSQL_DATABASE = "ma_base"

