import sqlite3

def __connect_to_db():
    return sqlite3.connect('german.db')


def __update(connection, topic_id):
    cursor = connection.cursor()
    cursor.execute('UPDATE lesson SET active=? WHERE id=?', (False, topic_id))
    connection.commit()


def get_topic():
    connection = None
    try:
        connection = __connect_to_db()
        cursor = connection.cursor()
        cursor.execute("SELECT id, topic FROM lesson WHERE active = 1 ORDER BY id ASC LIMIT 1;")
        topic = cursor.fetchone()

        # Update the fetch topic
        __update(connection, topic[0])

        return topic[1]

    except sqlite3.OperationalError as e:
        print(f'Database error: {e}')
    finally:
        connection.close()


if __name__ == '__main__':
    print(get_topic())