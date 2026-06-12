import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="dZpq8fn4vnVaKP4.root",
        password="nZFl3KlGtDV4TF8K",
        database="student_data",
        port=4000
    )

    return connection
