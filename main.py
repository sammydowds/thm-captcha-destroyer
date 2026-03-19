import argparse
from CaptchaDestroyer import CaptchaDestroyer

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-t", "--target", help="Target Url", required=True)
    parser.add_argument("-p", "--passwords", help="Password Filepath", required=True)
    parser.add_argument("-u", "--username", help="Username", required=True)

    args = parser.parse_args()

    CaptchaDestroyer(
        target=args.target, passwords=args.passwords, username=args.username
    )
