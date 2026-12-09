from shreya_ai.modules.network_tools import domain_info, dns_lookup, ssl_inspect
from shreya_ai.modules.website_tools import website_metadata, security_txt
from shreya_ai.modules.system_tools import network_interfaces
from shreya_ai.modules.file_tools import sha256_file

BANNER = """
╔══════════════════════════════════════╗
║       SANGHARSH-RECON / SHREYA AI    ║
║       Passive Network & System Tools║
╚══════════════════════════════════════╝
"""

def ask_target():
    return input("Enter domain (example.com): ").strip()

def main():
    while True:
        print(BANNER)
        print("01  Domain information")
        print("02  DNS records")
        print("03  SSL certificate")
        print("04  Website metadata")
        print("05  security.txt checker")
        print("06  Local network interfaces")
        print("07  SHA-256 file hasher")
        print("00  Exit")
        choice = input("\nSelect: ").strip()

        try:
            if choice == "01":
                domain_info(ask_target())
            elif choice == "02":
                dns_lookup(ask_target())
            elif choice == "03":
                ssl_inspect(ask_target())
            elif choice == "04":
                website_metadata(ask_target())
            elif choice == "05":
                security_txt(ask_target())
            elif choice == "06":
                network_interfaces()
            elif choice == "07":
                sha256_file(input("File path: ").strip())
            elif choice == "00":
                print("Goodbye.")
                break
            else:
                print("Invalid option.")
        except KeyboardInterrupt:
            print("\nCancelled.")
        except Exception as exc:
            print(f"Error: {exc}")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
