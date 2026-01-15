from profile.models.profile import Profile

class ProfileRepository:
    model = Profile

    def get_by_user(self, user):
        profile, created = self.model.objects.get_or_create(user=user)
        return profile

    def update(self, profile, **data):
        for key, value in data.items():
            setattr(profile, key, value)
        profile.save()
        return profile
