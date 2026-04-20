import networkx as nx
from pyvis.network import Network


def build_entity_graph(data):
    """
    Builds entity → event relationship graph
    """

    G = nx.Graph()

    for item in data:
        intel = item["intelligence"]
        event = intel["event"]
        score = intel["impact_score"]

        # Event node
        G.add_node(event, type="event", size=score)

        # Entity nodes
        for entity in intel["entities"]:
            G.add_node(entity, type="entity")

            # Link entity ↔ event
            G.add_edge(entity, event, weight=score)

    return G


def render_graph(G, output_file="entity_graph.html"):
    """
    Converts networkx graph → interactive HTML
    """

    net = Network(height="600px", width="100%", bgcolor="#111111", font_color="white")

    for node, attrs in G.nodes(data=True):

        if attrs.get("type") == "event":
            net.add_node(node, label=node, color="#ff4b4b", size=20)
        else:
            net.add_node(node, label=node, color="#4b9cff", size=15)

    for source, target, attrs in G.edges(data=True):
        net.add_edge(source, target, value=attrs.get("weight", 1))

    net.force_atlas_2based()
    net.show(output_file)

    return output_file