import sublime
import sublime_plugin


class HexToAsciiCommand(sublime_plugin.TextCommand):

    def run(self, edit):
        hexdig = '0123456789abcdefABCDEF'
        for region in reversed(list(self.view.sel())):
            hx = self.view.substr(region).strip('{} .,')
            groups = hx.replace(',', ' ').split()
            chars = []
            for group in groups:
                if group.lower().startswith('0x'):
                    group = group[2:]
                if not group or any(c not in hexdig for c in group):
                    sublime.error_message('Invalid hexadecimal number: "%s"' % group)
                    break
                if len(group) % 2:
                    sublime.status_message('Incomplete hexadecimal byte at the end of "%s"' % group)
                    break
                for i in range(0, len(group), 2):
                    chars.append(chr(int(group[i:i + 2], 16)))
            else:
                if chars:
                    self.view.replace(edit, region, ''.join(chars))
