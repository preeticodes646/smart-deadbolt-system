def mail():
    import smtplib
    from email.message import EmailMessage
    import imghdr

    Sender_Email = "pragati.code@gmail.com"
    Reciever_Email = "pragati.sct@gmail.com"

    Password ='grqheqzoutabdfzd'
    newMessage = EmailMessage()    #creating an object of EmailMessage class
    newMessage['Subject'] = "Test Email from ATM Security" #Defining email subject
    newMessage['From'] = Sender_Email  #Defining sender email
    newMessage['To'] = Reciever_Email  #Defining reciever email


    import requests
    import json
    
    # send_url = "http://api.ipstack.com/check?access_key=f0aa3d883536c94977cb4060e2fc4ffb"
    # geo_req = requests.get(send_url)
    # geo_json = json.loads(geo_req.text)
    # latitude = geo_json['latitude']
    # longitude = geo_json['longitude']
    # city = geo_json['city']
    # print(latitude,' ----------',longitude,city)

    #newMessage.set_content('Hi,Please help me urgently... \n Here I attached mylocation: \n Latitude is:'+str(latitude)+'\n Langitude is:'+str(longitude)) #Defining email body
    with open('abc.png', 'rb') as f:
        image_data = f.read()
        image_type = imghdr.what(f.name)
        image_name = f.name
    newMessage.add_attachment(image_data, maintype='image', subtype=image_type, filename=image_name)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        
        smtp.login(Sender_Email, Password)              
        smtp.send_message(newMessage)