Look for Digipi in Beacon packets
=================================

|PyPI| |Status| |Python Version| |License|

|Read the Docs| |Tests| |Codecov|

|pre-commit|

.. |PyPI| image:: https://img.shields.io/pypi/v/aprsd-digipi-plugin.svg
   :target: https://pypi.org/project/aprsd-digipi-plugin/
   :alt: PyPI
.. |Status| image:: https://img.shields.io/pypi/status/aprsd-digipi-plugin.svg
   :target: https://pypi.org/project/aprsd-digipi-plugin/
   :alt: Status
.. |Python Version| image:: https://img.shields.io/pypi/pyversions/aprsd-digipi-plugin
   :target: https://pypi.org/project/aprsd-digipi-plugin
   :alt: Python Version
.. |License| image:: https://img.shields.io/pypi/l/aprsd-digipi-plugin
   :target: https://opensource.org/licenses/MIT
   :alt: License
.. |Read the Docs| image:: https://img.shields.io/readthedocs/aprsd-digipi-plugin/latest.svg?label=Read%20the%20Docs
   :target: https://aprsd-digipi-plugin.readthedocs.io/
   :alt: Read the documentation at https://aprsd-digipi-plugin.readthedocs.io/
.. |Tests| image:: https://github.com/hemna/aprsd-digipi-plugin/workflows/Tests/badge.svg
   :target: https://github.com/hemna/aprsd-digipi-plugin/actions?workflow=Tests
   :alt: Tests
.. |Codecov| image:: https://codecov.io/gh/hemna/aprsd-digipi-plugin/branch/main/graph/badge.svg
   :target: https://codecov.io/gh/hemna/aprsd-digipi-plugin
   :alt: Codecov
.. |pre-commit| image:: https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white
   :target: https://github.com/pre-commit/pre-commit
   :alt: pre-commit


An `APRSD`_ plugin that watches incoming APRS position beacons for the
``digipi`` marker in the packet comment.

DigiPi stations advertise themselves by putting ``digipi`` in their beacon
comment.  This plugin counts those beacons and logs them, which makes it easy to
see how many DigiPi stations your iGate is hearing without digging through the
full APRS-IS feed.


Features
--------

* Matches ``GPSPacket`` beacons whose comment contains ``digipi``
  (case-insensitive)
* Writes each match to the normal APRSD packet log
* Counts matches and keeps up to 100 matching packets in memory
* Registers a ``DigipiStats`` producer with the APRSD stats collector, so the
  count shows up in APRSD's own stats output
* Logs an RX summary every 10 seconds: rate in packets/second, total and the
  delta for the last window
* Never transmits anything; every match returns ``NULL_MESSAGE``
* Honours the ``enabled`` option: when it is off the plugin registers no
  producer, starts no thread and does no per-packet work


Requirements
------------

* Python 3.7 or newer
* `APRSD`_ 5.1.0 or newer.  The plugin registers itself as a stats producer and
  packet monitor, and those protocols require an ``is_enabled()`` method, which
  APRSD 5.1.0 introduced.


Installation
------------

Install from PyPI:

.. code:: console

   $ pip install aprsd-digipi-plugin

Install from source:

.. code:: console

   $ git clone https://github.com/hemna/aprsd-digipi-plugin.git
   $ cd aprsd-digipi-plugin
   $ pip install .


Configuration
-------------

Add the plugin to the list of enabled plugins and, optionally, its own config
group in ``aprsd.conf``:

.. code:: ini

   [DEFAULT]
   enabled_plugins = aprsd_digipi_plugin.aprsd_digipi_plugin.DigipiFilterPlugin

   [aprsd_digipi_plugin]
   enabled = True

``enabled`` defaults to ``True``.  Set it to ``False`` to keep the plugin
installed but inactive.

The plugin ships an ``oslo.config.opts`` entry point, so ``aprsd sample-config``
includes the ``[aprsd_digipi_plugin]`` group when the package is installed.


What you get
------------

Every 10 seconds a summary line is logged:

.. code:: text

   RX Rate: 0.3 pps  Total RX: 1247 RX Last 10 secs: 3

Matching beacons also appear in the APRSD packet log, in whichever format
``log_packet_format`` selects (``compact`` by default, ``multiline`` if you
prefer the traditional block).  Packet logging has to be on, which is the
default (``enable_packet_logging = True``).

The stats collector exposes the plugin state as:

.. code:: json

   {"DigipiStats": {"rx": 1247, "packets": []}}

which is written out by APRSD's stats store and included when
``push_stats.push_url`` is configured.


How it works
------------

APRSD calls ``filter()`` for every received packet.  The plugin ignores anything
that is not a ``GPSPacket``, then checks whether the comment contains ``digipi``.
Matching packets are passed to the packet logger and counted by the
``DigipiStats`` singleton, which is registered with both the stats collector and
the packet collector.  ``DigiPiStatsThread`` runs alongside the APRSD threads and
logs the running totals every 10 seconds.

Counters and the packet list live in memory only and start again from zero when
APRSD restarts.


Contributing
------------

Contributions are very welcome.
To learn more, see the `Contributor Guide`_.


License
-------

Distributed under the terms of the `MIT license`_,
*Look for Digipi in Beacon packets* is free and open source software.


Issues
------

If you encounter any problems,
please `file an issue`_ along with a detailed description.


Credits
-------

This project was generated from `@hemna`_'s `APRSD Plugin Python Cookiecutter`_ template.

.. _@hemna: https://github.com/hemna
.. _Cookiecutter: https://github.com/audreyr/cookiecutter
.. _MIT license: https://opensource.org/licenses/MIT
.. _PyPI: https://pypi.org/
.. _APRSD: https://github.com/craigerl/aprsd
.. _APRSD Plugin Python Cookiecutter: https://github.com/hemna/cookiecutter-aprsd-plugin
.. _file an issue: https://github.com/hemna/aprsd-digipi-plugin/issues
.. _pip: https://pip.pypa.io/
.. github-only
.. _Contributor Guide: CONTRIBUTING.rst
