from .models import UserInfo


def auth_context(request):
    """
    Makes `logged_user` available in every template automatically.
    Used by base.html to decide whether to show Register/Login buttons
    or the Welcome dropdown in the navbar.
    """
    email = request.session.get('email')
    logged_user = None

    if email:
        logged_user = UserInfo.objects.filter(email=email).first()

    return {'logged_user': logged_user}
