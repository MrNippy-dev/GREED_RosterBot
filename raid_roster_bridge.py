"""Extract only Raid-Helper composition IDs from the designated announcement channel."""
import json
import re

PLAN_RE = re.compile(r'https://(?:www\.)?raid-helper\.(?:xyz|dev)/raidplan/([0-9]{17,22})(?![0-9])')
CHANNEL_RE = re.compile(r'(?:^|[^a-z0-9])raid-rosters$', re.IGNORECASE)
DEFAULT_AUTHOR = '579155972115660803'


def channel_allowed(channel_id, channel_name, guild_id, expected_guild, configured_id=''):
    """The private bridge can only read the configured guild's announcement channel."""
    if str(guild_id) != str(expected_guild):
        return False
    if configured_id:
        return str(channel_id) == str(configured_id)
    return bool(CHANNEL_RE.search(str(channel_name)))


def extract_plans(messages, authors=(DEFAULT_AUTHOR,)):
    """Read only messages attributed to configured Raid-Helper authors.

    Return IDs and a diagnostic status, not user names or the original messages.
    """
    ids = []
    matching = readable = 0
    authors = set(authors)
    for msg in messages:
        if str((msg.get('author') or {}).get('id')) not in authors:
            continue
        matching += 1
        content = msg.get('content') or ''
        embeds = msg.get('embeds') or []
        components = msg.get('components') or []
        if content or embeds or components:
            readable += 1
        for value in (content, json.dumps(embeds, ensure_ascii=False), json.dumps(components, ensure_ascii=False)):
            ids.extend(PLAN_RE.findall(value))
    status = ('ok' if ids else 'message_content_unavailable' if matching and not readable
              else 'no_composition_links' if matching else 'no_raid_helper_messages')
    return {'plan_ids': list(dict.fromkeys(ids)), 'status': status, 'message_count': matching}
