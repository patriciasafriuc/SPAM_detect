import argparse
import json
import sys
from pathlib import Path


def write_project_info(output_file):
    project_info = {
        "student_name": "Safriuc Patricia",
        "project_name": "Anti-spam",
        "student_alias": "we_link",
        "project_version": "3.0.0"
    }
    
    try:
        with open(output_file, 'w') as f:
            json.dump(project_info, f, indent=4)
        print(f"Project information written to {output_file}")
        
    except Exception as e:
        print(f"Error writing to {output_file}: {e}")
        sys.exit(1)





def spam(item):
    with open(item, 'r', encoding='utf-8', errors='ignore') as file:
        subject = file.readline()
        content =  file.read()
    
    string = item.name

    spam_words = {
        ' ad ' : 5, 'advertis' : 5, 'promot' : 5, 
        'sexual' : 6, 'sex' : 5, 'nude' : 6, ' bab' : 3, 'brothel': 6, 'drug' : 6, 'hot': 3, 'sleep': 4, 
        'sexy' : 6, 'impotence': 6, 'undress': 5, 'porn' : 6, 'blow' : 5, 'throat': 4, 'deep': 3, 'job': 4, 'erect' : 6, 
        'orgasm' : 6, 'pants' : 5, 'huge' : 4, 'hormone' : 6, 'single' : 5, 'viagra' : 6, 'pregnancy' : 5, 'pregnancies' : 5, 
        'africa' : 6, 'ghana' : 6, 'nigeria' : 6, 'lybia' : 6, 'thailand' : 5, 'brazil' : 5, 
        'purchase': 3, 'money': 4, 'insurance': 5, 'health': 2, 'femur': 4, 'income': 4, 'sale' : 3,
        'success' : 3, 'invest' : 4, 'crypto' : 3, 'pay' : 3, 'free' : 4, ' win' : 3, 'credit' : 3, 'cash': 3,
        'luxur' : 4, 'brand': 4, ' impress ' : 5, 
        'religio' : 4, 'moron' : 4, 'horoscope' : 5, ' rich ' : 4, 'overnight' : 4, 
        'position' : 3, 'click' : 4, 'expir' : 4, 'hurry': 4,  'clearance' : 3, 'gift' : 3, 'risk-free' : 5, 'no risk' : 5,
        'download' : 3, ' order' : 3, 'sign up' : 4, 'boss' : 5, 'life-changing' : 5, 'offer' : 4, 'satisf' : 4, 
        'price' : 3, 'dollar' : 3, 'consultation' : 3, 'trial' : 3,
        'member' : 3, 'exclusive' : 4, 'selected' : 3, ' weight ' : 5, 'scam' : 5, 'spam' : 5, 
        'f r e e' : 6, 's e x' : 6, ' cock ' : 6, ' ass ' : 6, 'butt' : 6,
        'financ' : 4, 'romantic' : 3, 'soulmate': 4, 'soul mate' : 4, 'matching' : 3, 'dating' : 5, 'special one' : 4, 'character' : 3, 
        'improper' : 3, 'trash' : 3, 'activ': 3, 'subscription' : 3, ' bank' : 5, 'security': 3, 
        'size matters' : 6, 'size does matter' : 6, 'supliment' : 4, 'enlargement' : 6, 'healthcare' : 3, 'do not reply' : 3, 
        'urgent' : 4, 'hacked' : 4, ' lad' : 3, 'get laid' : 6, 'sensual' : 6, 'criminal' : 4, ' tax ' : 4, 'trial': 3, 'login': 3, 
        'acquaintance' : 4, 'other half' : 4, 'muslim' : 5, 
        'bitch' : 6, 'fuck' : 6, 'cheap' : 5, 'luck' : 4, 'account' : 4, 'wedding' : 3, 
        'automat' : 3, 'fast-growing' : 4, 'market' : 3, 'adult' : 4, ',,' : 5, 'customer' : 3, 'client' : 3, 'linkedin' : 15,
        '66' : 4, '69' : 4, 'fund' : 4, 'card' : 3,  'partner' : 5,
        'relation' : 5, ' lov' : 3, 'pill' : 4, 'discreet': 4, 'medicin' : 3, 'virgin' : 6, ' boo' : 6, 'titt' : 6,
        'manhood' : 6, 'growth' : 4, 'benefi' : 3, 'sex life' : 6, 'fat loss' : 5, 'sweety' : 3, 'sweetie' : 3, 'sweetheart' : 3, 'manl' : 6, 
        'blocked' : 4, 'opportunity' : 4, ' alert ' : 4, 'horny' : 6, 'webinar' : 6,   
        'errekt' : 10, 

    }

    non_spam = {
        'truly' : -3, 'sincerely': -3, 'respectfully' : -3, 'thank' : -2, 
        'please' : -2, 'follow' : -3, 'good morning' : -2, 'good afternoon' : -2, 'regard' : -5, 'update' : -3, 
        'can you' : -3, 'could you' : -3, 'let me know' : -3, 'question' : -3, 
        'cheers' : -3, 'best wishes' : -3, 'bonjour' : -3, 'guten tag' : -3, 'this list is provided by': -3,
        'apologi' : -3, '\n>' : -3, '> >' : -6, 'mailing list' : -4, 'newsletter' : -3, 
        'problem' : -3, 'saludos' : -3, 'fwd' : -3, 'literature' : -3, 'child' : -2, 
        'original message' : -3, 'association' : -3, 'communication' : -4,  
    }

    special_chars = set('@#$%^&*()+=|/\\`~!')

    email_score = 0

    for char in special_chars:
        if char in subject:
            email_score += 4
    
    subject = subject.lower()

    for key in spam_words:
        if key in subject:
            email_score += 5
    
    if len(subject) < 16:
        email_score += 5


    if 're' in subject:
        email_score -= 5
        if content.count('\n') < 7:
           email_score += 14
    

    content = content.lower()
 

    if email_score < 7:

      if content.count('\n') < 7:
          email_score += 5


      if '\n\n\n\n\n' in content:
          email_score += 2


      for key in spam_words:
          if key in content:
              email_score += spam_words[key]


    for key in non_spam:
        if key in content:
          email_score += non_spam[key]


    if email_score > 5:
        string += '|inf'
    else:
        string += '|cln'

    return string




def scan_folder(folder_path, output_file):
    folder = Path(folder_path)
    output_path = Path(output_file)
    
    if not folder.exists() or not folder.is_dir():
        print(f"Error: Invalid folder path '{folder_path}'")
        sys.exit(1)
    
    try:
        with open(output_path, 'w') as out_file:
            for item in folder.iterdir():
                string = folder.name + '_' + spam(item)
                out_file.write(f"{string}\n")

        
        print(f"Scan complete. Results saved to {output_file}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)





def main():
    parser = argparse.ArgumentParser(
        description="Anti-spam"
    )

    parser.add_argument(
        '-info',
        metavar='output_file',
        type=str,
        help='Write project information to JSON file'
    )

    parser.add_argument(
        '-scan',
        nargs=2, 
        metavar=('FOLDER', 'OUTPUT_FILE'),
        help='Scan folder and write results to output file'
    )
    
    args = parser.parse_args()
    
    if args.info:
        write_project_info(args.info)

    if args.scan:
        folder_path, output_file = args.scan
        scan_folder(folder_path, output_file)
    


if __name__ == "__main__":
    main()
