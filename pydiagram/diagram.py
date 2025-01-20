from diagrams import Diagram, Edge
from diagrams.aws.storage import S3
from diagrams.onprem.compute import Server
from diagrams.aws.analytics import Redshift

with Diagram("My Design Diagram") :
    DataService = Server("Data Service")

    S3Storage = S3("S3 Bucket")

    MasterDB = Redshift("Redshift DW")
    
    DataService >> Edge(label="Sending data to S3") >> S3Storage 
    S3Storage >> Edge(label="Copying data to Redshift") >> MasterDB