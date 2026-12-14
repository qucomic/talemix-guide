import 'dart:io';

import 'package:ikan_core/ikan_core.dart';

Future<void> main(List<String> args) async {
  final root = Directory(args.single);
  final importer = RuleImportService();
  final rules = importer.importFromJsonText(
    File('${root.path}/rule_example/all.json').readAsStringSync(),
  );
  if (rules.length != 4) throw StateError('Expected four sample rules.');

  File fixture(String url) {
    final uri = Uri.parse(url);
    final segments = uri.pathSegments.skipWhile((part) => part != 'fixtures');
    if (segments.isEmpty) throw StateError('Unexpected request: $url');
    return File('${root.path}/${segments.join('/')}');
  }

  Future<String> fetch(Rule rule, String url) => fixture(url).readAsString();

  final search = RuleSearchService(fetcher: fetch);
  final discover = RuleDiscoverService(fetcher: fetch);
  final chapters = RuleChapterService(fetcher: fetch);
  for (final rule in rules) {
    final kind = rule.contentType;
    final file = File('${root.path}/rule_example/${kind.name}.json');
    if (importer.importFromJsonText(file.readAsStringSync()).single.id !=
        rule.id) {
      throw StateError('Individual import differs from the bundle: ${rule.id}');
    }
    final items = await search.search(rules: [rule], keyword: 'demo');
    final discovered = await discover.discover(rules: [rule]);
    if (items.single.url != discovered.single.url) {
      throw StateError('Search and discovery results differ: ${rule.id}');
    }
    final list = await chapters.chaptersFor(items.single, rule: rule);
    final result = await chapters.contentDocumentFor(list.single, rule: rule);
    final expected = switch (kind) {
      RuleContentType.novel => ChapterContentType.text,
      RuleContentType.manga => ChapterContentType.images,
      RuleContentType.video => ChapterContentType.video,
      RuleContentType.audio => ChapterContentType.audio,
      _ => throw StateError('Unexpected sample type: $kind'),
    };
    if (result.isEmpty || result.type != expected) {
      throw StateError('Invalid content for ${rule.id}: ${result.type}');
    }
    switch (result.type) {
      case ChapterContentType.text:
        if (!result.text.contains('lantern'))
          throw StateError('Unexpected text');
      case ChapterContentType.images:
        if (!fixture(result.images.single).existsSync())
          throw StateError('Image missing');
      case ChapterContentType.video:
        if (!fixture(result.videoResources.single.url.toString()).existsSync())
          throw StateError('Video missing');
      case ChapterContentType.audio:
        if (!fixture(result.audioResource!.url.toString()).existsSync())
          throw StateError('Audio missing');
    }
    stdout.writeln('${rule.id}: imported, discovered, searched and parsed');
  }
}
