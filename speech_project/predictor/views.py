from django.http import JsonResponse

def predict(request):
    if request.method == "POST":
        text = request.POST.get("text")

        # TEMP logic (we will replace with ML later)
        if text and len(text) > 20:
            result = "Autism"
        else:
            result = "Normal"

        return JsonResponse({"prediction": result})

    return JsonResponse({"error": "Invalid request"})