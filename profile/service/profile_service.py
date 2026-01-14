from profile.repositories.profile_repository import ProfileRepository

class ProfileService:
    repository = ProfileRepository()

    def get_my_profile(self, user):
        return self.repository.get_by_user(user)

    def update_my_profile(self, user, data):
        profile = self.repository.get_by_user(user)
        return self.repository.update(profile, **data)
