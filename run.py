import datetime

def main():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 35)
    print("   Hello World iz Python aplikacije!")
    print(f"   Čas zagona: {now}")
    print("=" * 35)

if __name__ == "__main__":
    main()
