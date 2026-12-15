"""
The point of this script is to grab a random image from Unsplash within a certain set of topics (set by the user at run) and return a downloaded image.
The images will be 1920x1080 resolution (perfect for wallpapers!)
"""

import requests, os, json

wants_params = input("Would you like to enter parameters? (y/N) ")

PHOTOS_URL = "https://api.unsplash.com/photos/random"
BASE_URL = "https://api.unsplash.com"
params = {
        'client_id': os.environ['UNSPLASH_ACCESS_KEY'],
        }

param_list = ["collections", "topics", "username", "query", "content_filter"]

if wants_params == 'y':
    while(True):
        param_input = """
    (1) collections: Public collection ID(‘s) to filter selection.
    (2) topics: Public topic ID(‘s) to filter selection. 
    (3) username: Limit selection to a single user.
    (4) query: Limit selection to photos matching a search term.
    (5) content_filter: Limit results by content safety. 

    Which parameter would you like to add? (1-5, hit d when you're done)
    """
        user_input = input(param_input)
        if user_input == 'd': break
        try: 
            user_input = int(user_input)
            param = param_list[int(user_input)-1]
            
            r = requests.get(f"{BASE_URL}/{param}/", params=params)
            rjson = r.json()
            if user_input == 2 or user_input == 1:
                print("Options:")
                for d in rjson:
                    print(f"{d['title']}")
                option = input("Enter your selection as it is written above (caps matters!). To enter multiple, separate by a comma: ")
                choices = option.split(',')
                add_params = ''
                for choice in choices:
                    choice = choice.strip()
                    for d in rjson:
                        if d['title'] == choice:
                            add_params = f"{add_params}{d['id']},"
                params[str(param)] = add_params[:-1]
            elif user_input == 5:
                filter = input("Would you like 'high' content filter or 'low' content filter? (Enter either 'low' or 'high') ")
                params['content_filter'] = filter
            
        except Exception as e:
            print(type(e).__name__, e)
            print("Please enter a number from 1-5")
        
    params['orientation'] = 'landscape'
    res = requests.get(f"{PHOTOS_URL}/", params=params)
    # print(json.dumps(res.json(), indent=4))

    resj = res.json()

    full_url = resj['urls']['full']
    author = str(resj['user']['name']).title()
    cam_info = resj['exif']
    location = resj['location']['name']

    filename = input("Enter a filename for the image: ")

    if not filename.endswith(".jpg"): filename = f"{filename}.jpg"

    image = requests.get(full_url)
    with open (filename, 'wb') as file:
        file.write(image.content)
    with open("photo_info.txt", "w") as file:
        c = f"""Author: {author}
Location: {location}
Camera: {cam_info['name']}, {cam_info['exposure_time']} exposure, f{cam_info['aperture']} aperture, {cam_info['iso']} iso
        """
        file.write(c)

    print(f"Image written to {filename}, image info written to photo_info.txt")
    
