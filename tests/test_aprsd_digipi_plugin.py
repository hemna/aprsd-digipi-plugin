#!/usr/bin/env python

"""Tests for `aprsd_digipi_plugin` package."""

import pytest


@pytest.fixture
def response():
    """Sample pytest fixture.

    See more at: http://doc.pytest.org/en/latest/fixture.html
    """
    # import requests
    # return requests.get('https://github.com/audreyr/cookiecutter-pypackage')


def test_content(response):
    """Sample pytest test function with the pytest fixture as an argument."""
    # from bs4 import BeautifulSoup
    # assert 'GitHub' in BeautifulSoup(response.content).title.string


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
