from oslo_config import cfg


plugin_group = cfg.OptGroup(
    name="aprsd_digipi_plugin",
    title="APRSD Slack Plugin settings",
)

plugin_opts = [
    cfg.BoolOpt(
        "enabled",
        default=True,
        help="Enable the plugin? When false the plugin does not monitor "
        "packets or report stats.",
    ),
]

ALL_OPTS = plugin_opts


def register_opts(cfg):
    cfg.register_group(plugin_group)
    cfg.register_opts(ALL_OPTS, group=plugin_group)


def list_opts():
    return {
        plugin_group.name: plugin_opts,
    }
