import random
from fastapi import Request

def generate_captcha(request: Request, force: bool = False):
    """
    Generates a simple math question and stores the answer in the session.
    If 'force' is False and a question already exists in the session, 
    returns the existing question to handle double-GET issues.
    """
    if not force and 'captcha_question' in request.session and 'captcha_answer' in request.session:
        print(f"DEBUG: Using existing captcha from session: '{request.session['captcha_question']}'")
        return request.session['captcha_question']

    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operation = random.choice(['+', '-'])
    
    if operation == '+':
        result = num1 + num2
    else:
        # Avoid negative results for simplicity
        if num1 < num2:
            num1, num2 = num2, num1
        result = num1 - num2
        
    question = f"{num1} {operation} {num2}"
    request.session['captcha_answer'] = str(result)
    request.session['captcha_question'] = question
    print(f"DEBUG: Generated NEW captcha '{question}' with answer '{result}'")
    return question

def verify_captcha(request: Request, user_answer: str):
    """
    Verifies the user's answer against the one stored in the session.
    Does NOT clear the answer from the session.
    """
    stored_answer = request.session.get('captcha_answer')
    print(f"DEBUG: Verifying captcha. User provided: '{user_answer}', Session stored: '{stored_answer}'")
    
    if stored_answer is None:
        print("DEBUG: Captcha verification failed: No answer stored in session.")
        return False
        
    matches = str(user_answer).strip() == stored_answer
    if not matches:
        print(f"DEBUG: Captcha verification failed: '{user_answer}' != '{stored_answer}'")
    else:
        print("DEBUG: Captcha verification successful.")
        
    return matches

def clear_captcha(request: Request):
    """
    Clears the captcha question and answer from the session.
    """
    if 'captcha_answer' in request.session:
        del request.session['captcha_answer']
    if 'captcha_question' in request.session:
        del request.session['captcha_question']
    print("DEBUG: Captcha cleared from session.")
