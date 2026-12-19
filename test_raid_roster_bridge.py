import unittest
from raid_roster_bridge import channel_allowed, extract_plans, DEFAULT_AUTHOR


class BridgeTests(unittest.TestCase):
    def test_extract_only_author_and_composition_links(self):
        a='123456789012345678'
        b='123456789012345679'
        c='123456789012345680'
        messages=[
            {'author':{'id':DEFAULT_AUTHOR},'content':f'https://raid-helper.xyz/raidplan/{a}',
             'embeds':[{'description':f'[Composition Tool](https://raid-helper.xyz/raidplan/{b})'}],
             'components':[{'url':f'https://raid-helper.dev/raidplan/{a}'}]},
            {'author':{'id':'another'},'content':f'https://raid-helper.xyz/raidplan/{c}'},
            {'author':{'id':DEFAULT_AUTHOR},'content':f'https://raid-helper.xyz/event/{c}'},
        ]
        self.assertEqual(extract_plans(messages)['plan_ids'],[a,b])
        self.assertEqual(extract_plans(messages)['status'],'ok')

    def test_channel_scope(self):
        self.assertTrue(channel_allowed('123','⚔️・raid-rosters','guild','guild'))
        self.assertFalse(channel_allowed('123','general','guild','guild'))
        self.assertFalse(channel_allowed('123','raid-rosters','other','guild'))
        self.assertFalse(channel_allowed('123','raid-rosters','guild','guild','999'))
        self.assertTrue(channel_allowed('999','renamed','guild','guild','999'))

    def test_diagnostics(self):
        self.assertEqual(extract_plans([])['status'],'no_raid_helper_messages')
        self.assertEqual(extract_plans([{'author':{'id':DEFAULT_AUTHOR}}])['status'],'message_content_unavailable')
        self.assertEqual(extract_plans([{'author':{'id':DEFAULT_AUTHOR},'content':'No link'}])['status'],'no_composition_links')


if __name__=='__main__':unittest.main()
