import base64
import face_recognition
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.views.decorators.csrf import csrf_exempt
from .models import UserImages


def register_page(request):
    return render(request, 'register.html')


def login_page(request):
    return render(request, 'login.html')


@csrf_exempt
def register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        face_image_data = request.POST.get('face_image')

        if not username or not face_image_data:
            return JsonResponse({'status': 'error', 'message': 'Username and face image are required.'})

        # Check if user already exists
        if User.objects.filter(username=username).exists():
            return JsonResponse({'status': 'error', 'message': 'Username is already taken.'})

        try:
            # Decode Base64 Image
            format, imgstr = face_image_data.split(';base64,')
            ext = format.split('/')[-1]
            face_image = ContentFile(base64.b64decode(imgstr), name=f"{username}.{ext}")

            # Create User and Save Face Image
            user = User.objects.create_user(username=username)
            UserImages.objects.create(user=user, face_image=face_image)

            return JsonResponse({'status': 'success', 'message': 'User registered successfully!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})


@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        face_image_data = request.POST.get('face_image')

        # Check if user exists in DB
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Invalid username.'})

        try:
            # Decode Uploaded Base64 Image
            format, imgstr = face_image_data.split(';base64,')
            ext = format.split('/')[-1]
            uploaded_image = ContentFile(base64.b64decode(imgstr), name=f"login_{username}.{ext}")

            # Load and Extract Encodings for Uploaded Image
            uploaded_face_image = face_recognition.load_image_file(uploaded_image)
            uploaded_encodings = face_recognition.face_encodings(uploaded_face_image)

            if not uploaded_encodings:
                return JsonResponse({'status': 'error', 'message': 'No face detected in live video stream.'})

            uploaded_face_encoding = uploaded_encodings[0]

            # Retrieve Latest Stored Face Image for the User
            user_image_obj = UserImages.objects.filter(user=user).last()
            if not user_image_obj or not user_image_obj.face_image:
                return JsonResponse({'status': 'error', 'message': 'No registered face found for this user.'})

            # Load and Extract Encodings for Stored Image
            stored_image_path = user_image_obj.face_image.path
            stored_face_image = face_recognition.load_image_file(stored_image_path)
            stored_encodings = face_recognition.face_encodings(stored_face_image)

            if not stored_encodings:
                return JsonResponse({'status': 'error', 'message': 'Failed to process stored facial features.'})

            stored_face_encoding = stored_encodings[0]

            # Compare Facial Encodings
            match = face_recognition.compare_faces([stored_face_encoding], uploaded_face_encoding)

            if match[0]:
                return JsonResponse({'status': 'success', 'message': 'Login successful!'})
            else:
                return JsonResponse({'status': 'error', 'message': 'Face recognition failed. Access denied.'})

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})