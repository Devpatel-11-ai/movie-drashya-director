class AccountService:
    @staticmethod
    def mark_verified(user):
        user.is_verified=True; user.save(update_fields=["is_verified"]); return user
