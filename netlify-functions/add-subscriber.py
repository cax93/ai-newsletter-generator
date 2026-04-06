import json
import requests
import os

def handler(event, context):
    """
    Netlify Function to add subscribers to MailerLite when form is submitted.
    """
    
    # MailerLite configuration
    MAILERLITE_API_KEY = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI0IiwianRpIjoiMzlhMTI2ZTc5NzkxMDliMzZjMjZiMWMzN2Y5ZTExMGRmN2UyOGRhNmZkNTlhYmU3MDRjZDZhMTk4NDMwZDM0MDk1NzllN2IyZGQyM2QyNDQiLCJpYXQiOjE3NzU0OTMzOTYuNzE1ODM4LCJuYmYiOjE3NzU0OTMzOTYuNzE1ODQsImV4cCI6NDkzMTE2Njk5Ni43MTA1OCwic3ViIjoiMjI0OTAxMCIsInNjb3BlcyI6W119.jG75luRj6F2v35vUtKoRcvmB611iqnlRXRPEHvfbUzPrOApyTaXlIPRAI3ngB88VgG6oHGEmp8cM5XSFgnYTsD0aaK-2kd8Ms26lmQ0OpI_7FAXhJ0C0LEbWIoi0g8Nt5AxBV_C4y3WRKCo45xl7WuNN7DwiXJjzJzK4U53Sx7XGWIF4uBAFIcKmCioBliCXxQF0-Kukg-8JqlyMBY3zfMuhXiOQhcjRW2Vz1SLlPTELh_9z3qeFMfwNGd07G0nFpN3ou_tgr_c9WHq0_0WPrvb4ThXPZ7hPi3ShQyG-LxtQPcjIJne24eX3uR_ECRsntDcM1TgNbVc3LvCveAReK-PvOf9c8VaPfGqfPwUmoRC5hcWwmtKY9r-ENjY_ANdIOAZPcw31q1qPoh4sH2sRZrqk9EVIWfzbToudNwRIIO9Bt9C_cYUkFzx7bVhnk5QNDHHKK_t6Do_5T6ZqcaM2znKeMoXVCDzhfQGwe6Ld8TknTSU7U7d9fWL0iw5f54GHwguDmttQ8Gvufhn3OgvQSAepuhGP80Z7oOFYO9KWICHR1kSd4t80jc1-8_SMCUAsFrtPNtIzfKvrtUsMHR5cGjJPddHw3d_C8QipfXXPTlpxWS3nxyLAZtBv892g2I-VuaVZ_fEHYgvpQQ946hVTvMByZ5BtMa6IcRZUCPtfOl0"
    GROUP_ID = "184018454624339698"
    MAILERLITE_API_URL = "https://connect.mailerlite.com/api/subscribers"
    
    # Handle HTTP methods
    if event['httpMethod'] != 'POST':
        return {
            'statusCode': 405,
            'body': json.dumps({'error': 'Method not allowed'})
        }
    
    try:
        # Parse form data from Netlify Forms submission
        if 'application/x-www-form-urlencoded' in event.get('headers', {}).get('content-type', ''):
            # Parse URL-encoded form data
            import urllib.parse
            form_data = urllib.parse.parse_qs(event['body'])
            email = form_data.get('email', [''])[0]
        else:
            # Try to parse as JSON
            body = json.loads(event['body'])
            email = body.get('email', '')
        
        if not email:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Email address is required'})
            }
        
        # MailerLite API request
        headers = {
            'Authorization': f'Bearer {MAILERLITE_API_KEY}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        payload = {
            'email': email,
            'groups': [GROUP_ID]
        }
        
        response = requests.post(MAILERLITE_API_URL, headers=headers, json=payload)
        
        if response.status_code in [200, 201]:
            return {
                'statusCode': 200,
                'headers': {
                    'Location': '/success.html'
                },
                'body': json.dumps({'message': 'Successfully subscribed to newsletter'})
            }
        else:
            print(f"MailerLite API error: {response.status_code} - {response.text}")
            return {
                'statusCode': 500,
                'body': json.dumps({'error': 'Failed to subscribe. Please try again.'})
            }
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Internal server error'})
        }