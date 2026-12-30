# Apache Hadoop 3.5.0 Installation and Configuration

## Project Overview
Installation and configuration of Apache Hadoop 3.5.0 using Ubuntu WSL2 on Windows.

## Technologies Used
- Apache Hadoop 3.5.0
- Java JDK 17
- Ubuntu WSL2
- OpenSSH

## Configuration Files
- core-site.xml
- hdfs-site.xml
- mapred-site.xml
- yarn-site.xml

## Installation Steps
1. Install Java JDK 17.
2. Install Apache Hadoop 3.5.0.
3. Configure JAVA_HOME and HADOOP_HOME.
4. Configure Hadoop XML files.
5. Configure passwordless SSH.
6. Format the NameNode.
7. Start HDFS using start-dfs.sh.
8. Verify services using jps.

## Verification
The following Hadoop services were successfully started:
- NameNode
- DataNode
- SecondaryNameNode

## Hadoop Web Interface
http://localhost:9870

## Environment
Ubuntu 26.04 LTS running through WSL2 on Windows.

## Project Status
Hadoop 3.5.0 installed and HDFS successfully running.
