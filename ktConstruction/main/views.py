from django.shortcuts import render
from .models import *
from django.core.mail import mail_admins
from django.contrib import messages

def index(request):
    context = {
        'title': 'Accueil | KTC',
        "selected_tab": "home",
    }

    return render(request, "main/index.html",context)

def about(request):
    context = {
        'title': 'about | KTC',
        "selected_tab": "about",
    }

    return render(request, "main/about.html",context)

def contact(request):

    if request.POST:
        name = request.POST.get('nom')
        email = request.POST.get('mail')
        message = request.POST.get('message')

        try:
            new_message_user = Message_User.objects.create(name = name, email = email, message = message)
            new_message_user.save()
            
            
            sujet = "message aux adminitrateur du site de qualisable"
            corps_message = f"""
                    Nom: {name}
                    Email: {email}
                    Message: {message}
                """

                # Envoyer le message  aux administrateurs
            mail_admins(
                subject=sujet,
                message=corps_message,
            )
            messages.success(request, "message  envoyer avec succes")

        except Exception as e:
            
            messages.error(request, f"Une erreur est survenue lors de l'envoi de votre message")
            
            
    
    context = {
        'title': 'Nos Contact | KTC',
        "selected_tab": "contact",
    }

    return render(request, "main/contact.html",context)


# def privacy_policy(request):
#     context = {
#         'title': 'Politique de confidentialité | KTC',
#     }

#     return render(request, "main/privacy-policy.html",context)

# def legal_mention(request):
#     context = {
#         'title': 'Mentions légales | KTC',
#     }

#     return render(request, "main/legal-mention.html",context)


