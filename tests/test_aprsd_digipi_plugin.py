#!/usr/bin/env python

"""Tests for the `aprsd_digipi_plugin` package."""

import aprsd_digipi_plugin
from aprsd_digipi_plugin.conf import main


def test_list_opts_exposes_plugin_group():
    """The plugin conf registers the aprsd_digipi_plugin option group."""
    opts = dict(main.list_opts())
    assert "aprsd_digipi_plugin" in opts
    names = [o.name for o in opts["aprsd_digipi_plugin"]]
    assert "enabled" in names


def test_package_version_available():
    """The distribution is installed and reports a version."""
    assert aprsd_digipi_plugin.__version__


def test_digipi_stats_is_enabled_follows_config():
    """DigipiStats.is_enabled() has to report the plugin's own config flag."""
    from unittest import mock

    from oslo_config import cfg

    from aprsd_digipi_plugin.aprsd_digipi_plugin import DigipiStats

    CONF = cfg.CONF
    with mock.patch.object(CONF.aprsd_digipi_plugin, "enabled", True):
        assert DigipiStats().is_enabled() is True
    with mock.patch.object(CONF.aprsd_digipi_plugin, "enabled", False):
        assert DigipiStats().is_enabled() is False


def test_digipi_stats_conforms_to_aprsd_protocols():
    """A producer/monitor missing is_enabled() fails register() on aprsd 5.1.0."""
    from aprsd.packets.collector import PacketMonitor
    from aprsd.stats.collector import StatsProducer

    from aprsd_digipi_plugin.aprsd_digipi_plugin import DigipiStats

    assert isinstance(DigipiStats, StatsProducer)
    assert isinstance(DigipiStats, PacketMonitor)
