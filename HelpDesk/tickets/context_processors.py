def user_role(request):
    is_support = False

    if request.user.is_authenticated:
        is_support = request.user.groups.filter(
            name='Support'
        ).exists()

    return {
        'is_support': is_support
    }
