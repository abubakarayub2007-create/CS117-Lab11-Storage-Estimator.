# CS-117 Lab 10: Digital File Storage & Transfer Estimator
# Calculates total storage (MB and GB), ideal transfer time, and optional backup storage.

student_name = input("Enter your name: ").strip()
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies (0 if none): "))

if (
    file_count < 0
    or average_size_mb < 0
    or number_of_backup_copies < 0
    or upload_speed_mbps <= 0
):
    print("Error: Counts, sizes, and backups must be non-negative, and upload speed must be greater than 0.")
else:
    # Storage calculations
    total_mb = file_count * average_size_mb
    total_gb = total_mb / 1024
    total_storage_with_backups_mb = total_mb * (1 + number_of_backup_copies)
    total_storage_with_backups_gb = total_storage_with_backups_mb / 1024

    total_megabits = total_mb * 8
    transfer_seconds = total_megabits / upload_speed_mbps
    transfer_minutes = transfer_seconds / 60

 feature-realistic-transfer
realistic_seconds = transfer_seconds / 0.80
    realistic_minutes = realistic_seconds / 60

    print("\n*** Storage & Network Transfer Summary ***")

   print("\n=== Digital Storage & Transfer Report ===")
 main
    print("Student:", student_name)
    print(f"Total storage (MB): {total_mb:.2f}")
    print(f"Approx. total storage (GB): {total_gb:.2f}")
    print(f"Ideal transfer time (seconds): {transfer_seconds:.2f}")
    print(f"Ideal transfer time (minutes): {transfer_minutes:.2f}")
    print(f"Realistic transfer time (minutes, 80% eff.): {realistic_minutes:.2f}")
    print(f"Total storage including backups (MB): {total_storage_with_backups_mb:.2f}")
    print(f"Approx. total storage including backups (GB): {total_storage_with_backups_gb:.2f}")