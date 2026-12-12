from database import connect


class Communication:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]
        self.role_id = session["active_role"]["role_id"]

    def viewAnnouncements(self):
        query = "SELECT * FROM announcements WHERE school_id = %s AND status = 'published' AND (target_role_id IS NULL OR target_role_id = %s) AND (publish_at IS NULL OR publish_at <= NOW()) AND (expires_at IS NULL OR expires_at >= NOW()) ORDER BY created_at DESC"
        self.mycursor.execute(query, (self.school_id, self.role_id))
        return {"status": True, "message": "Announcements loaded", "data": self.mycursor.fetchall()}

    def createAnnouncement(self, title, content, target_role_id=None):
        try:
            query = "INSERT INTO announcements (school_id, created_by_school_user_id, title, content, target_role_id, status) VALUES (%s, %s, %s, %s, %s, 'published')"
            self.mycursor.execute(query, (self.school_id, self.school_user_id, title, content, target_role_id))
            return {"status": True, "message": "Announcement published successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewNotifications(self):
        self.mycursor.execute("SELECT * FROM notifications WHERE school_id = %s AND school_user_id = %s ORDER BY created_at DESC", (self.school_id, self.school_user_id))
        return {"status": True, "message": "Notifications loaded", "data": self.mycursor.fetchall()}

    def markNotificationRead(self, notification_id):
        self.mycursor.execute("UPDATE notifications SET is_read = 1, read_at = NOW() WHERE school_id = %s AND school_user_id = %s AND notification_id = %s", (self.school_id, self.school_user_id, notification_id))
        return {"status": self.mycursor.rowcount > 0, "message": "Notification marked as read" if self.mycursor.rowcount else "Notification not found"}
