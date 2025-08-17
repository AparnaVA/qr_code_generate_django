import base64
import io
from django.shortcuts import render
import qrcode
from .forms import qrform

# Create your views here.

def qr(request):
    qr_code_image = None
    qr_code_image_data = None

    if request.method == 'POST':
        form = qrform(request.POST)
        if form.is_valid():
            text_input = form.cleaned_data['text_input']

            # Generate the QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=4,
                border=4,
            )
            qr.add_data(text_input)
            qr.make(fit=True)

            qr_code_image = qr.make_image(fill_color="black", back_color="white").convert('RGB')

           
            buffer = io.BytesIO()
            qr_code_image.save(buffer, format="PNG")
            qr_code_image_data = base64.b64encode(buffer.getvalue()).decode()

    else:
        form = qrform()

    return render(request, 'generate_qrcode.html', {'form': form, 'qr_code_image_data':qr_code_image_data})