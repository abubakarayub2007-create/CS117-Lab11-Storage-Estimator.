# CS-117 Lab 10: Digital File Storage & Transfer Estimator
# Calculates total storage (MB and GB), ideal transfer time, and optional backup storage.

student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies (0 if none): "))

# Storage calculations
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_storage_with_backups_mb = total_mb * (1 + number_of_backup_copies)
total_storage_with_backups_gb = total_storage_with_backups_mb / 1024


total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Total storage including backups (MB):", total_storage_with_backups_mb)
print("Approx. total storage including backups (GB):", total_storage_with_backups_gb)