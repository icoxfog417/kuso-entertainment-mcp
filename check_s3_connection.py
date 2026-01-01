#!/usr/bin/env python3
"""Check AWS S3 connection by listing buckets."""

import os
import boto3
from botocore.exceptions import ClientError, NoCredentialsError

def check_s3_connection():
    """Test S3 connection by listing buckets (equivalent to 'aws s3 ls')."""
    try:
        # Set default region if not configured
        if not os.getenv('AWS_REGION') and not os.getenv('AWS_DEFAULT_REGION'):
            os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'
            print(f"ℹ Using default region: us-east-1\n")

        # Check credentials info
        session = boto3.Session()
        credentials = session.get_credentials()

        if credentials:
            print("AWS Credentials found:")
            print(f"  Access Key: {credentials.access_key[:10]}...")
            print(f"  Session Token: {'Yes' if credentials.token else 'No'}")
            region = session.region_name or 'us-east-1'
            print(f"  Region: {region}\n")

        # Create S3 client
        s3_client = boto3.client('s3')

        # List buckets
        response = s3_client.list_buckets()

        print("✓ Successfully connected to AWS S3!")
        print(f"\nFound {len(response['Buckets'])} bucket(s):")

        for bucket in response['Buckets']:
            print(f"  - {bucket['Name']} (created: {bucket['CreationDate']})")

        return True

    except NoCredentialsError:
        print("✗ AWS credentials not found or not configured")
        print("Please configure AWS credentials using environment variables or AWS config file")
        return False

    except ClientError as e:
        error_code = e.response['Error']['Code']
        print(f"✗ AWS S3 connection failed with error: {error_code}")
        print(f"  Message: {e.response['Error']['Message']}")
        return False

    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False

if __name__ == "__main__":
    success = check_s3_connection()
    exit(0 if success else 1)
