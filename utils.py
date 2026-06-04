from kavenegar import *
from django.core.files import File
from pathlib import Path
from PIL import Image
from io import BytesIO

def create_random_code(count):
    import random
    count-=1
    return random.randint(10**count, 10**(count+1)-1)
#====================================================   
def send_sms(mobile_number, active_code, pattern):
    try:
        api = KavenegarAPI('4E676B72724744735261736A43416E4A7A446A5447727051664F4C5A6F65774B2B774850595465426A676F3D')
        params = {
            'receptor': mobile_number,
            'template': pattern,
            'token': active_code,
            'type': 'sms',#sms vs call
        }   
        response = api.verify_lookup(params)
        # print(response)
    except APIException as e: 
        print(e)
    except HTTPException as e: 
        print(e)
#====================================================   
# def send_sms(mobile_number, message):   #ارسال تکی  
#     try:
#         api = KavenegarAPI('4E676B72724744735261736A43416E4A7A446A5447727051664F4C5A6F65774B2B774850595465426A676F3D')
#         params = {'sender': '1000596446','receptor': mobile_number,'message': message}   
#         response = api.sms_send(params)
#         return response
#     except APIException as e: 
#             print (f'error1:{e}')
#     except HTTPException as e: 
#             print (f'error2:{e}')
#====================================================   

def send_group_sms(mobile_number_list, message):   #ارسال گروهی 
    pass
    # try:
    #     api = KavenegarAPI('4E676B72724744735261736A43416E4A7A446A5447727051664F4C5A6F65774B2B774850595465426A676F3D')
    #     params = {
    #         'sender': ["30002626","30002627","30002727"],#Array of String
    #         'receptor': ["09037525580","09377840388","09305593584"],
    #         'message': ["وب سرویس ارسال","وب سرویس پیامک","کاوه نگار"],#Array of String
            
    #     } 
    #     response = api.sms_sendarray(params)
    #     # print(response)
    # except APIException as e: 
    #     print(e)
    # except HTTPException as e: 
    #     print(e)
#====================================================  
import os
from uuid import uuid4

# @deconstructible
class FileUpload:
    def __init__(self, dir, prefix):
        self.dir = dir
        self.prefix = prefix
        
    def upload_to(self, instance, filename):
        filename, ext = os.path.splitext(filename)
        return f'static/media/{self.dir}/{self.prefix}/{uuid4()}{ext}'
    
# image_types = {
#     "jpg": "JPEG",
#     "jpeg": "JPEG",
#     "png": "PNG",
#     "gif": "GIF",
#     "tif": "TIFF",
#     "tiff": "TIFF",
# }

# def image_resize(image):
#     # Open the image using Pillow
#     if image:
#         img = Image.open(image)
#         # check if either the width or height is greater than the max
#         if img.width > 250 or img.height > 250:
#             output_size = (250, 250)
#             # Create a new resized “thumbnail” version of the image with Pillow
#             img.thumbnail(output_size)
#             # Find the file name of the image
#             img_filename = Path(image.file.name).name
#             # Spilt the filename on “.” to get the file extension only
#             img_suffix = Path(image.file.name).name.split(".")[-1]
#             # Use the file extension to determine the file type from the image_types dictionary
#             img_format = image_types[img_suffix]
#             # Save the resized image into the buffer, noting the correct file type
#             buffer = BytesIO()
#             img.save(buffer, format=img_format)
#             # Wrap the buffer in File object
#             file_object = File(buffer)
#             # Save the new resized file as usual, which will save to S3 using django-storages
#             image.save(img_filename, file_object)
