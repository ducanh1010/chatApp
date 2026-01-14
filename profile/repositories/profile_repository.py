from profile.models.profile import Profile

class ProfileRepository:
    model = Profile

    def get_by_user(self, user):
        return self.model.objects.get(user=user)

    def update(self, profile, **data):
        for key, value in data.items():
            setattr(profile, key, value)
        profile.save()
        return profile
