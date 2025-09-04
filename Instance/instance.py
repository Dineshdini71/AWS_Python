import boto3
no_of_vm = int(input("Enter You're Vm's, Ex: 1 or 3: "))
region = input('Enter the region: ')
client = boto3.client('ec2', region_name= region)
sg = 'sg-08dcac83468662616'
subnets = ['subnet-0c11759411986c39c','subnet-0ba16220c4488c26d','subnet-0f5328a54bffcda19']
user_data = """
#!/bin/bash
sudo apt update -y 
sudo apt install nginx -y
sudo systemctl start nginx
"""
for i in range(no_of_vm):
    create_instances = client.run_instances(
        ImageId='ami-0360c520857e3138f',
        InstanceType='t2.micro',
        KeyName='diwakar_keypair',
        MaxCount=1,
        MinCount=1,
        SubnetId=subnets[i],
        UserData=user_data,
        SecurityGroupIds=[
            sg
        ],
        TagSpecifications=[
            {
                'ResourceType': 'instance',
                'Tags': [
                    {
                        'Key': 'Name',
                        'Value': 'RANCHERss-'+ str(i + 1)
                    },
                    {
                        'Key': 'env',
                        'Value': 'dev'
                    },
                ]
            },
        ],
    )
# instance_id = create_instances['Instances'][0]['InstanceId']
# print("Launched Instance ID:", instance_id)
# delete = client.terminate_instances(
#     InstanceIds=[
#         'i-00de83afc1a61ffb4','i-00de83afc1a61ffb4'
#         ],
# )

# ------------------------------ Docker Install in below ---------------------

# import boto3
# import random
#
# # take number of VMs from user
# no_of_vm = int(input("Enter number of VMs (Ex: 1 or 3): "))
#
# client = boto3.client('ec2', region_name='us-east-1')
#
#
# # security group
# sg = 'sg-08dcac83468662616'
#
# # available subnets
# subnets = [
#     'subnet-0c11759411986c39c',
#     'subnet-0ba16220c4488c26d',
#     'subnet-0f5328a54bffcda19'
# ]
#
# # corrected user data script
# user_data = """#!/bin/bash
# curl -fsSL https://get.docker.com | sh
# usermod -aG docker ubuntu
# systemctl enable docker
# systemctl start docker
# """
#
# for i in range(no_of_vm):
#     create_instances = client.run_instances(
#         ImageId='ami-0360c520857e3138f',  # make sure AMI exists in your region
#         InstanceType='t2.micro',
#         KeyName='diwakar_keypair',
#         MaxCount=1,
#         MinCount=1,
#         SubnetId=random.choice(subnets),  # pick random subnet
#         UserData=user_data,
#         SecurityGroupIds=[sg],
#         TagSpecifications=[
#             {
#                 'ResourceType': 'instance',
#                 'Tags': [
#                     {
#                         'Key': 'Rancher',
#                         'Value': 'RANCHER-' + str(i + 1)
#                     },
#                     {
#                         'Key': 'env',
#                         'Value': 'dev'
#                     },
#                 ]
#             },
#         ],
#     )
#
#     print(f"VM {i+1} launched successfully!")

## Secret Key : 9fh5hSzg1c/dhNam4oHyJKuuCnNlnTMIKioWWmEA