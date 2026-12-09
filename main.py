import requests
import os 
os.makedirs("downloads",exist_ok=True)
with open("urls.txt","r") as f:
    urls=f.readlines()

image_number=1
downloaded_count=0
failed_count=0
for url in urls:
    cleaned_url=url.strip()
    if cleaned_url==(""):
        continue

    try:
        server=requests.get(cleaned_url,timeout=30)
        server.raise_for_status()
        
    except requests.exceptions.RequestException as error:
        print("Download Failed!",error)
        failed_count=failed_count+1
        continue
    content_type = server.headers.get("Content-Type", "")
    
    if not content_type.startswith("image/"):
        print("Not an image. Skipping:", cleaned_url)
        failed_count=failed_count+1
        continue
    extension = content_type.split("/")[-1]

    filename="downloads/image_"+ str(image_number)+ "." + extension 
    with open(filename,"wb") as image_url:
        image_url.write(server.content)
    downloaded_count=downloaded_count+1    
    print("Download Successful!")

    image_number=image_number+1
    print(server.status_code)
    print(cleaned_url)

print("----------------------")
print("Total images downloaded:", downloaded_count)
print("Total failed URLs:", failed_count)              
