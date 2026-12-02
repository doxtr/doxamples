from sphinx_diagrams import SphinxDiagram
from diagrams import Cluster
from diagrams.aws.compute import ECS
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with SphinxDiagram(title="Meridian Service Cluster", show=False):
    lb = ELB("edge-lb")
    with Cluster("Workers"):
        workers = [ECS("api-1"), ECS("api-2")]
    db = RDS("ledger-db")
    lb >> workers >> db
