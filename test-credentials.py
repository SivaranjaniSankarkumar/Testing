#!/usr/bin/env python3
"""
Test script for GuardDuty credential exposure detection
WARNING: These are DUMMY credentials for testing only
"""

# Dummy AWS credentials (these won't work but will trigger GuardDuty)
AWS_ACCESS_KEY_ID = "AKIAYQ5UQ55XS6D4TAVE"
AWS_SECRET_ACCESS_KEY = "7SUw8sw0WvlNXc/jbEqwGHFHjCs3FCRWDmtO3UWB"
AWS_REGION = "us-east-1"

def main():
    print("This script contains dummy AWS credentials for GuardDuty testing")
    print(f"Access Key: {AWS_ACCESS_KEY_ID}")
    print("Never use real credentials in code!")

if __name__ == "__main__":
    main()