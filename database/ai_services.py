from database.db import connect

conn = connect()

class AIServices:

    # Register or update an AI service
    def register_service(
        self,
        service_code,
        service_name,
        description=None,
        is_available=True
    ):
        conn = connect()
        cursor = conn.cursor()

        try:
            query = """
                INSERT INTO ai_services
                (service_code, service_name, description, is_available)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    service_name = VALUES(service_name),
                    description = VALUES(description),
                    is_available = VALUES(is_available)
            """

            cursor.execute(query, (
                service_code,
                service_name,
                description,
                int(is_available)
            ))

            return True

        except Exception as e:
            print(f"Error registering AI service: {e}")
            return False

        finally:
            cursor.close()

    # Retrieve all AI services
    def get_services(self):
        conn = connect()
        cursor = conn.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM ai_services
                ORDER BY service_name ASC
            """)

            return cursor.fetchall()

        except Exception as e:
            print(f"Error retrieving AI services: {e}")
            return []

        finally:
            cursor.close()

    # Retrieve one AI service
    def get_service(self, service_code):
        conn = connect()
        cursor = conn.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT *
                FROM ai_services
                WHERE service_code = %s
            """, (service_code,))

            return cursor.fetchone()

        except Exception as e:
            print(f"Error retrieving AI service: {e}")
            return None

        finally:
            cursor.close()

    # Enable or disable an AI service
    def set_availability(self, service_code, available):
        conn = connect()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                UPDATE ai_services
                SET is_available = %s
                WHERE service_code = %s
            """, (int(available), service_code))

            return cursor.rowcount > 0

        except Exception as e:
            print(f"Error updating AI service: {e}")
            return False

        finally:
            cursor.close()

    # Delete an AI service
    def delete_service(self, service_code):
        conn = connect()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                DELETE FROM ai_services
                WHERE service_code = %s
            """, (service_code,))

            return cursor.rowcount > 0

        except Exception as e:
            print(f"Error deleting AI service: {e}")
            return False

        finally:
            cursor.close()

    # Register default AI services
    def initialize_services(self):

        services = [
            (
                "GEMINI",
                "Google Gemini",
                "Google Gemini API integration",
                True
            ),
            (
                "GROQ",
                "Groq",
                "Groq API integration",
                True
            )
        ]

        for service in services:
            self.register_service(*service)

    print("AI services initialized successfully.")
