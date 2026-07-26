#!/usr/bin/env python3

# checksum. Malware Bazaar


# heuristics. YARA

import yara_x, pathlib

rules = yara_x.compile('''
  rule overWritesFiles { 
    meta: list directory contents and overwrite files in write mode
    strings: 
      $open_file_write_mode = /with open(.+, *'w' *,.+) as/ nocase
      $list_dir_contents = /os.listdir(.+)/
    condition: 
      $open_file_write_mode and $list_dir_contents
  }
''')
def scan_file():
  scanner = yara_x.Scanner(rules)
  targetPath = pathlib.Path(r"C:\Users\fuqia\Documents\uni\comp6841\project\Code\virus_1.py")
  results = scanner.scan_file(targetPath)
  # results = rules.scan(b"foobar")

  for rule in results.matching_rules:
      print(f"{rule.identifier} {rule.metadata}")

def check_behaviour():
# assert results.matching_rules[0].identifier == "test"
# assert results.matching_rules[0].patterns[0].identifier == "$a"
# assert results.matching_rules[0].patterns[0].matches[0].offset == 0
# assert results.matching_rules[0].patterns[0].matches[0].length == 6