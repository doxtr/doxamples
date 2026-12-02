Tables, Lists & Code
====================

Standard Tables
---------------

Simple Table
^^^^^^^^^^^^

================  ==========  ========
Component         Protocol    Port
================  ==========  ========
Edge Gateway      HTTPS       443
Token Broker      gRPC/TLS    8443
Telemetry Probe   HTTP/2      9090
================  ==========  ========

Grid Table
^^^^^^^^^^

+-------------------+------------------+-------------------------+
| Tier              | SLA Target       | Replication Mode        |
+===================+==================+=========================+
| Platinum          | 99.99%           | Synchronous 3-AZ        |
+-------------------+------------------+-------------------------+
| Standard          | 99.95%           | Asynchronous Cross-AZ   |
+-------------------+------------------+-------------------------+

List Table
^^^^^^^^^^

.. list-table:: Edge Cluster Capacity Profile
   :header-rows: 1
   :widths: 30 25 45

   * - Profile
     - vCPU / RAM
     - Workload Notes
   * - Edge Compact
     - 4 vCPU / 8 GiB
     - Single-region TLS ingress
   * - Edge High-Throughput
     - 16 vCPU / 32 GiB
     - Multi-tenant policy caching

Lists
-----

- Top-level service checks

  1. Verify TLS certificate chain
  2. Probe gRPC health endpoint

     - Inspect upstream pool weights

Definition List
   Structured term paired with concise technical explanation.

Code Blocks
-----------

.. code-block:: python
   :caption: policy/evaluator.py
   :linenos:
   :emphasize-lines: 3

   def allow_request(claims: dict[str, str], scope: str) -> bool:
       scopes = claims.get("scope", "").split()
       return scope in scopes

.. code-block:: bash
   :caption: Deploy & Verify

   helm upgrade --install meridian charts/meridian --wait

.. code-block:: json
   :caption: runtime-config.json

   {
     "region": "eu-central-1",
     "timeout_ms": 250,
     "tls": "1.3"
   }

Figures & Light/Dark Image Swap
-------------------------------

.. figure:: ../data/latency_benchmark.png
   :alt: Meridian P99 request latency chart across services
   :width: 85%
   :align: center

   Service latency distribution (automatically swaps to ``_dark.png`` in dark mode).
