import cx_Oracle


def get_estimate_from_db(carrier_name, invoice_month, db_user, db_password, db_dsn):
    connection = cx_Oracle.connect(db_user, db_password, db_dsn)
    cursor = connection.cursor()
    query = f"""
        SELECT sum(duration_minutes), sum(amount)
        FROM wholesale_traffic
        WHERE partner_id = :carrier_name AND month = :invoice_month
    """
    cursor.execute(query, carrier_name=carrier_name, invoice_month=invoice_month)
    result = cursor.fetchone()
    cursor.close()
    connection.close()
    if result:
        return {"our_minutes": result[0], "our_amount": result[1]}
    return None


if __name__ == "__main__":
    # Example usage
    print(get_estimate_from_db("Carrier_X", "2023-10", "user", "password", "dsn"))
