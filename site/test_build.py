from markupsafe import escape
import json
import re
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import build
from unittest.mock import patch

class Links(HTMLParser):
 def __init__(self):
  super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.links.append(a[k])

class BuildTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
  # Test fixtures must not collide with or depend on real articles and drafts.
  for n in ('content','templates','assets','static'):
   shutil.copytree(build.BASE/n,self.root/n,ignore=shutil.ignore_patterns('articles','reference') if n=='content' else None)
  shutil.copytree(build.BASE/'fixtures/articles',self.root/'content/articles',dirs_exist_ok=True)
 def tearDown(self):self.temp.cleanup()
 def text(self,name):return (self.root/'dist'/name).read_text(encoding='utf-8')
 def meta(self,slug):
  p=self.root/'content/articles'/slug/'meta.json';return p,build.read_json(p)
 def test_scheduled_article_boundary(self):
  from datetime import datetime
  p,m=self.meta('japanese-note');m.update(draft=False,date='2026-10-04',publish_at='2026-10-04T09:00:00+09:00');p.write_text(json.dumps(m),encoding='utf-8')
  before=datetime.fromisoformat('2026-10-03T23:59:59+00:00')
  after=datetime.fromisoformat('2026-10-04T00:00:00+00:00')
  self.assertNotIn('japanese-note',[a['slug'] for a in build.load_articles(self.root/'content',now=before)])
  self.assertIn('japanese-note',[a['slug'] for a in build.load_articles(self.root/'content',now=after)])
  self.assertIn('japanese-note',[a['slug'] for a in build.load_articles(self.root/'content',preview=True,now=before)])
 def test_scheduled_article_requires_timezone(self):
  p,m=self.meta('japanese-note');m['publish_at']='2026-10-04T09:00:00';p.write_text(json.dumps(m),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'timezone'):build.load_articles(self.root/'content')
 def test_same_day_articles_are_ordered_by_publication_time(self):
  for slug,hour in (('logistic-example','18'),('japanese-note','09')):
   p,m=self.meta(slug);m.update(draft=False,date='2026-01-01',publish_at=f'2026-01-01T{hour}:00:00+09:00')
   p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  self.assertEqual(re.findall(r'data-article="([^"]+)"',self.text('writing.html')),['logistic-example','japanese-note'])
 def test_preserves_records(self):
  site=build.read_json(self.root/'content/site.json');build.build(self.root)
  self.assertEqual(len(site['publications']),12);self.assertEqual(len(site['activities']),70)
  for a in site['activities']:self.assertIn('activity-'+a['id'],self.text('activity.html'))
  for p in site['publications']:self.assertIn(p['doi'],self.text('publication.html'))
 def test_home_profile_and_navigation(self):
  build.build(self.root);home=self.text('index.html')
  self.assertIn(f'content="0;url={build.SITE_URL}"',self.text('home.html'))
  self.assertIn(f'rel="canonical" href="{build.SITE_URL}"',self.text('home.html'))
  self.assertNotIn('id="growth-2023"',home);self.assertNotIn('software-RLR',home)
  self.assertIn('favicon.svg',home);self.assertIn('msvalidate.01',home)
  self.assertNotIn('isometric',home)
  self.assertNotIn('aria-hidden="true"',home)
  profile=self.text('profile.html')
  self.assertNotIn('Best Award',profile);self.assertNotIn('Functional Specialization',profile)
  self.assertIn('Bachelor’s degree in Fisheries Science, Department of Aquaculture Life Science, School of Fisheries Sciences, Hokkaido University',profile)
  self.assertNotIn('Aquaculture and Life Science',profile);self.assertNotIn('Faculty of Fisheries Sciences',profile)
  positions=[home.index('>'+label+'</a>') for label in build.NAV.values()]
  self.assertEqual(positions,sorted(positions))
 def test_legacy_redirects_and_canonical(self):
  build.build(self.root)
  for old,new in build.LEGACY_REDIRECTS.items():
   page=self.text(old)
   self.assertIn('http-equiv="refresh" content="0;url='+build.SITE_URL+new+'"',page)
   self.assertIn('rel="canonical" href="'+build.SITE_URL+new+'"',page)
   self.assertNotIn('noindex',page)
  self.assertIn('<title>Articles on PK/PD',self.text('gallery.html'));self.assertIn('<meta name="description"',self.text('gallery.html'))
  self.assertNotIn('Page moved:',self.text('home.html'))
  self.assertEqual(build.LEGACY_REDIRECTS['ja/about.html'],'profile.html')
  self.assertFalse((self.root/'dist/article/article_00.html').exists())
  self.assertNotIn('article/article_00.html',self.text('writing.html'))
  self.assertTrue((self.root/'dist/google1f49d64928618d22.html').is_file())
  sitemap=self.text('sitemap.xml')
  self.assertNotIn('/ja/',sitemap);self.assertNotIn('/en/',sitemap);self.assertNotIn('home.html',sitemap)
  for old in build.LEGACY_REDIRECTS:self.assertNotIn(build.SITE_URL+old+'<',sitemap)
  self.assertIn('rel="canonical" href="'+build.SITE_URL+'"',self.text('index.html'))
  for key in build.NAV:
   self.assertNotIn('noindex',self.text(key+'.html'))
   self.assertNotIn('isometric',self.text(key+'.html'))
 def test_profile_has_no_topic_collections(self):
  build.build(self.root)
  self.assertNotIn('Selected analyses',self.text('profile.html'))
  self.assertNotIn('topics/',self.text('profile.html'))
 def test_real_site_has_no_manually_assigned_topics(self):
  site=build.read_json(build.BASE/'content/site.json')
  self.assertNotIn('analysis_topics',site)
  self.assertTrue(all(path.startswith('topics/') for path in site['legacy_topic_paths']))
 def test_english_summary_and_social_metadata(self):
  p,m=self.meta('japanese-note');m.update(draft=False,updated='2026-09-30',english={'title':'English title','summary':'English summary.'});p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  page=self.text('writing/japanese-note.html')
  self.assertIn('<section class="abstract" lang="en"',page);self.assertIn('English summary.',page)
  data=json.loads(re.search(r'application/ld\+json">(.*?)</script>',page)[1])
  self.assertEqual(data['dateModified'],'2026-09-30');self.assertEqual(data['datePublished'],'2026-09-26')
  self.assertEqual(data['alternativeHeadline'],'English title')
  self.assertIn('article:modified_time" content="2026-09-30"',page)
  p,m=self.meta('japanese-note');m['english']={'title':'x'};p.write_text(json.dumps(m),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'english'):build.load_articles(self.root/'content')
 def test_drafts_and_stale_files(self):
  build.build(self.root,preview=True);keep=self.root/'dist/manual.txt';keep.write_text('keep')
  self.assertTrue((self.root/'dist/writing/japanese-note.html').exists())
  build.build(self.root)
  self.assertFalse((self.root/'dist/writing/japanese-note.html').exists());self.assertTrue(keep.exists())
 def test_single_language_article(self):
  p,m=self.meta('japanese-note');m['draft']=False;p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root,strict_translations=True)
  self.assertIn('lang="ja"',self.text('writing/japanese-note.html'))
  self.assertIn('writing/japanese-note.html',self.text('writing.html'))
  self.assertFalse((self.root/'dist/writing/japanese-note-en.html').exists())
 def test_optional_translation_review(self):
  p,m=self.meta('logistic-example');m['reviewed']={'en':build.fingerprint(p.parent,m)};p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root,preview=True,strict_translations=True)
  with (p.parent/'shared/model.R').open('a') as f:f.write('\n# change\n')
  with self.assertRaises(ValueError):build.build(self.root,preview=True,strict_translations=True)
 def test_single_source_working_paper(self):
  p,m=self.meta('japanese-note');m['draft']=False;m['category']='paper';p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  self.assertIn('writing/japanese-note.html',self.text('publication.html'))
 def test_local_links(self):
  build.build(self.root,preview=True)
  for path in (self.root/'dist').rglob('*.html'):
   parsed=Links();parsed.feed(path.read_text(encoding='utf-8'))
   for link in parsed.links:
    u=urlsplit(link)
    if u.scheme or u.netloc:continue
    target=(path.parent/unquote(u.path)).resolve() if u.path else path
    self.assertTrue(target.exists(),f'{path}: {link}')
    if u.fragment:
     p=Links();p.feed(target.read_text(encoding='utf-8'));self.assertIn(unquote(u.fragment),p.ids)
 def test_static_resources(self):
  build.build(self.root)
  for path in (self.root/'static').rglob('*'):
   if path.is_file():
    output=self.root/'dist'/path.relative_to(self.root/'static')
    self.assertTrue(output.is_file())
    if path.suffix in ('.pdf','.png','.ipynb'):self.assertEqual(path.read_bytes(),output.read_bytes())
  self.assertNotIn('site/',self.text('sitemap.xml'))
 def test_svg_assets_are_safe_and_well_formed(self):
  expected={'favicon.svg'}
  self.assertEqual(expected,{p.name for p in (self.root/'assets').glob('*.svg')})
  forbidden=('script','foreignobject')
  external=('http://','https://','//','data:','javascript:')
  for path in (self.root/'assets').glob('*.svg'):
   tree=ET.parse(path)
   for element in tree.iter():
    self.assertNotIn(element.tag.rsplit('}',1)[-1].lower(),forbidden,path.name)
    for key,value in element.attrib.items():
     name=key.rsplit('}',1)[-1].lower()
     self.assertFalse(name.startswith('on'),f'{path.name}: event handler {name}')
     if name=='href':self.assertFalse(value.lower().startswith(external),f'{path.name}: external reference')
 def test_sitemap_lastmod_feed_and_home_recent(self):
  p,m=self.meta('japanese-note');m.update(draft=False,date='2026-10-04',updated='2026-10-06');p.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','a':'http://www.w3.org/2005/Atom'}
  rows={u.find('s:loc',ns).text:u.find('s:lastmod',ns) for u in ET.fromstring(self.text('sitemap.xml')).findall('s:url',ns)}
  article=build.SITE_URL+'writing/japanese-note.html'
  self.assertEqual(rows[article].text,'2026-10-06')
  self.assertEqual(rows[build.SITE_URL+'writing.html'].text,'2026-10-06')
  self.assertIsNone(rows[build.SITE_URL+'profile.html'])
  feed=ET.fromstring(self.text('feed.xml'))
  ids=[e.find('a:id',ns).text for e in feed.findall('a:entry',ns)]
  self.assertIn(article,ids)
  self.assertEqual(len(ids),len(set(ids)))
  self.assertIn('Sitemap: '+build.SITE_URL+'feed.xml',self.text('robots.txt'))
  home=self.text('index.html')
  self.assertIn('application/atom+xml',home)
  self.assertIn('Recent writing',home);self.assertIn('writing/japanese-note.html',home)
  self.assertIn('PK/PD and Mathematical Biology',home);self.assertLessEqual(build.display_width(re.search(r'<title>(.*?)</title>',home)[1]),60)
  p,m=self.meta('japanese-note');m['updated']='2026-10-01';p.write_text(json.dumps(m),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'updated is before date'):build.build(self.root)
 def test_preview_has_no_feed(self):
  build.build(self.root,preview=True)
  self.assertFalse((self.root/'dist/feed.xml').exists())
  self.assertNotIn('application/atom+xml',self.text('index.html'))
 def test_shared_code_traversal(self):
  p=self.root/'content/articles/japanese-note/ja.md';p.write_text('{{code:r:../meta.json}}',encoding='utf-8')
  with self.assertRaises(ValueError):build.build(self.root,preview=True)
 def test_missing_article_body(self):
  p,m=self.meta('japanese-note');m['locales']['en']={'title':'English','summary':'Summary'};p.write_text(json.dumps(m),encoding='utf-8')
  with self.assertRaises(ValueError):build.build(self.root,preview=True)
 def test_figures_get_size_and_lazy_loading(self):
  import struct,zlib
  folder=self.root/'content/articles/logistic-example';(folder/'shared/figures').mkdir(parents=True,exist_ok=True)
  png=b'\x89PNG\r\n\x1a\n'+struct.pack('>I',13)+b'IHDR'+struct.pack('>IIBBBBB',640,480,8,2,0,0,0);png+=struct.pack('>I',zlib.crc32(png[12:29]))
  (folder/'shared/figures/a.png').write_bytes(png)
  (folder/'shared/figures/b.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"></svg>',encoding='utf-8')
  self.assertEqual(build.image_size(folder/'shared/figures/a.png'),(640,480))
  self.assertEqual(build.image_size(folder/'shared/figures/b.svg'),(300,200))
  article=dict(folder=folder,slug='logistic-example')
  body=build.add_image_attributes('<img alt="a" src="shared/logistic-example/figures/a.png" /><img alt="b" src="shared/logistic-example/figures/b.svg" />',article)
  first,second=re.findall(r'<img[^>]*>',body)
  self.assertIn('width="640" height="480"',first);self.assertNotIn('lazy',first)
  self.assertIn('width="300" height="200"',second);self.assertIn('loading="lazy"',second)
 def test_article_lead_related_breadcrumb_and_llms(self):
  p=self.root/'content/site.json';site=build.read_json(p)
  site['analysis_topics']=[{'label':'Example','articles':['logistic-example','japanese-note']}]
  p.write_text(json.dumps(site),encoding='utf-8')
  for slug in ('logistic-example','japanese-note'):
   mp,m=self.meta(slug);m['draft']=False
   if slug=='japanese-note':m['english']={'title':'Logistic growth response','summary':'Logistic growth and population model response.'}
   mp.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  page=self.text('writing/japanese-note.html')
  _,m=self.meta('japanese-note')
  self.assertIn('<p class="lead">'+m['locales']['ja']['summary']+'</p>',page)
  self.assertNotIn('関連する解析',page);self.assertIn('href="../writing-ja.html"',page)
  self.assertIn('"BreadcrumbList"',page)
  data=json.loads(re.search(r'application/ld\+json">(.*?)</script>',page)[1]);self.assertEqual(data['@type'],'Article')
  llms=self.text('llms.txt')
  self.assertIn('writing/japanese-note.html',llms);self.assertIn('(article in Japanese)',llms)
  build.build(self.root,preview=True)
  self.assertFalse((self.root/'dist/llms.txt').exists())

 def test_social_card_is_published_only_with_its_article(self):
  png=b'\x89PNG\r\n\x1a\n'+b'0'*20
  for slug in ('logistic-example','japanese-note'):
   (self.root/'content/articles'/slug/'og.png').write_bytes(png)
  mp,m=self.meta('logistic-example');m['draft']=False;mp.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  self.assertEqual((self.root/'dist/writing/og/logistic-example.png').read_bytes(),png)
  self.assertFalse((self.root/'dist/writing/og/japanese-note.png').exists())
  self.assertIn('writing/og/logistic-example.png',self.text('writing/logistic-example.html'))
  self.assertIn('assets/og-default.png',self.text('profile.html'))
 def test_seo_warnings_are_advisory(self):
  mp,m=self.meta('logistic-example');m['draft']=False
  m['locales']['en']['title']='A very long question title that search engines will certainly cut off somewhere';mp.write_text(json.dumps(m),encoding='utf-8')
  result=build.build(self.root)
  joined=' '.join(result['seo_warnings'])
  self.assertIn('Title is cut in search results',joined);self.assertIn('logistic-example/en',joined)
  self.assertIn('No social card (og.png)',joined)
  m['locales']['en']['seo_title']='Short question';mp.write_text(json.dumps(m),encoding='utf-8')
  self.assertNotIn('Title is cut in search results (',' '.join(w for w in build.build(self.root)['seo_warnings'] if 'logistic-example/en' in w))
  self.assertEqual(build.display_width('PK'),2);self.assertEqual(build.display_width('用量'),4)
 def test_reference_list_must_follow_apa(self):
  mp,m=self.meta('logistic-example');m['draft']=False;mp.write_text(json.dumps(m),encoding='utf-8')
  body=mp.parent/'en.md';text=body.read_text(encoding='utf-8')
  body.write_text(text+'\n\n## References\n\n1. <span id="ref-1"></span>Smith J, Doe A. A title. J Pharm. 2020;1:1-2.\n',encoding='utf-8')
  joined=' '.join(build.build(self.root)['seo_warnings'])
  self.assertIn('Reference is not in APA 7 style',joined);self.assertIn('logistic-example/en ref 1',joined)
  body.write_text(text+'\n\n## References\n\n1. <span id="ref-1"></span>Smith, J., & Doe, A. (2020). A title. *Journal of Pharmacy*, *1*, 1–2.\n',encoding='utf-8')
  self.assertNotIn('Reference is not in APA 7 style',' '.join(build.build(self.root)['seo_warnings']))
 def test_search_text_does_not_unreview_a_translation(self):
  mp,m=self.meta('logistic-example')
  before=build.fingerprint(mp.parent,m)
  m['locales'][m['source_language']].update(seo_title='Shorter',seo_description='A shorter description that is long enough to be a description.')
  self.assertEqual(build.fingerprint(mp.parent,m),before)
  m['locales'][m['source_language']]['summary']+=' Changed.'
  self.assertNotEqual(build.fingerprint(mp.parent,m),before)
 def test_seo_text_must_be_non_empty(self):
  mp,m=self.meta('logistic-example');m['locales']['ja']['seo_title']=' ';mp.write_text(json.dumps(m),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'seo_title'):build.load_articles(self.root/'content',preview=True)

 def test_chronological_index_without_clustering(self):
  for slug in ('logistic-example','japanese-note'):
   mp,m=self.meta(slug);m['draft']=False;mp.write_text(json.dumps(m),encoding='utf-8')
  with patch.dict('sys.modules',{'article_topics':None,'topic_embeddings':None}):
   build.build(self.root)
  page=self.text('writing.html')
  slugs=[a['slug'] for a in build.load_articles(self.root/'content')]
  self.assertEqual(re.findall(r'data-article="([^"]+)"',page),slugs)
  self.assertIn('writing/logistic-example-en.html',page)
  self.assertNotIn('By topic',page);self.assertNotIn('by-topic',page)
  self.assertFalse((self.root/'dist/assets/article-topics.json').exists())
  self.assertNotIn('/topics/',self.text('sitemap.xml'))
  self.assertNotIn('## Topics',self.text('llms.txt'))
  article=self.text('writing/japanese-note.html')
  self.assertNotIn('Detected topic',article);self.assertNotIn('../topics/',article)
  self.assertRegex(article,r'Kumakura, D\. \(2026, [A-Z][a-z]+ \d+\)\. <i>')
 def test_legacy_topic_path_is_validated(self):
  p=self.root/'content/site.json';site=build.read_json(p)
  site['legacy_topic_paths']=['../Bad Slug']
  p.write_text(json.dumps(site),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'legacy topic path'):build.build(self.root,preview=True)

 def test_language_sitemap_and_live_topics(self):
  p=self.root/'content/site.json';site=build.read_json(p)
  site['analysis_topics']=[{'label':'Example','slug':'example','description':'Example topic.','articles':['logistic-example','japanese-note']}]
  p.write_text(json.dumps(site),encoding='utf-8')
  mp,m=self.meta('logistic-example');m['draft']=False;mp.write_text(json.dumps(m),encoding='utf-8')
  build.build(self.root)
  ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','x':'http://www.w3.org/1999/xhtml'}
  rows=ET.fromstring(self.text('sitemap.xml')).findall('s:url',ns)
  for row in rows:
   if '/writing/logistic-example' in row.find('s:loc',ns).text:
    alternatives={a.attrib['hreflang']:a.attrib['href'] for a in row.findall('x:link',ns)}
    self.assertEqual(set(alternatives),{'ja','en','x-default'})
    self.assertEqual(alternatives['en'],alternatives['x-default'])
  page=self.text('writing.html')
  self.assertEqual(re.findall(r'data-article="([^"]+)"',page),['logistic-example'])
  self.assertNotIn('japanese-note',page)
  original=self.text('writing/logistic-example.html');translated=self.text('writing/logistic-example-en.html')
  schema=lambda html:json.loads(re.search(r'application/ld\+json">(.*?)</script>',html)[1])
  self.assertIn('workTranslation',schema(original));self.assertNotIn('translationOfWork',schema(original))
  self.assertIn('translationOfWork',schema(translated));self.assertNotIn('workTranslation',schema(translated))

 def test_scheduled_article_enters_chronological_list_when_due(self):
  mp,m=self.meta('logistic-example');m['draft']=False;mp.write_text(json.dumps(m),encoding='utf-8')
  mp,m=self.meta('japanese-note');m.update(draft=False,date='2099-01-01',publish_at='2099-01-01T09:00:00+09:00')
  mp.write_text(json.dumps(m),encoding='utf-8');build.build(self.root)
  self.assertNotIn('japanese-note',self.text('writing.html'))
  m.update(date='2000-01-01',publish_at='2000-01-01T09:00:00+09:00')
  mp.write_text(json.dumps(m),encoding='utf-8');build.build(self.root)
  self.assertEqual(re.findall(r'data-article="([^"]+)"',self.text('writing.html')),['logistic-example','japanese-note'])
  legacy=build.read_json(self.root/'content/site.json')['legacy_topic_paths'][0]
  for path in (legacy,'topics/cluster-1.html','topics/cluster-10.html'):
   self.assertIn('url='+build.SITE_URL+'writing.html"',self.text(path))
   self.assertNotIn('by-topic',self.text(path))
   self.assertNotIn(build.SITE_URL+path+'<',self.text('sitemap.xml'))

 def test_software_pages(self):
  self.publish_fixtures()
  site=build.read_json(self.root/'content/site.json')
  site['software'][0]['related_articles']=['japanese-note']
  (self.root/'content/site.json').write_text(json.dumps(site),encoding='utf-8')
  build.build(self.root)
  article=self.text('writing/japanese-note.html')
  self.assertIn(f'href="../software/{site["software"][0]["slug"]}.html" hreflang="en"',article)
  self.assertIn('href="../writing-ja.html"',article)
  for sw in site['software']:
   url='software/'+sw['slug']+'.html'
   page=self.text(url)
   for expected in (sw['id'],sw['url'],'SoftwareSourceCode','BreadcrumbList',sw['summary']):self.assertIn(expected,page,url)
   self.assertIn(url,self.text('software.html'));self.assertIn(url,self.text('sitemap.xml'))
   self.assertIn(sw['id'],self.text('llms.txt'))
  self.assertIn('remotes::install_github',self.text('software/pkident.html'))
 def test_software_list_exists_once_per_language(self):
  build.build(self.root)
  site=build.read_json(self.root/'content/site.json')
  en=self.text('software.html');ja=self.text('software-ja.html')
  self.assertIn('<html lang="en">',en);self.assertIn('<html lang="ja">',ja)
  for sw in site['software']:
   for key in ('status','list_description'):
    self.assertIn(str(escape(sw[key])),en,sw['id']);self.assertNotIn(str(escape(sw[key])),ja,sw['id'])
    self.assertIn(str(escape(sw['ja'][key])),ja,sw['id']);self.assertNotIn(str(escape(sw['ja'][key])),en,sw['id'])
   self.assertIn(sw['url'],ja);self.assertIn('software/'+sw['slug']+'.html',ja)
  for page in (en,ja):
   self.assertIn('hreflang="ja" href="'+build.SITE_URL+'software-ja.html"',page);self.assertIn('hreflang="x-default" href="'+build.SITE_URL+'software.html"',page)
  self.assertIn('<link rel="canonical" href="'+build.SITE_URL+'software-ja.html">',ja)
  self.assertIn('"inLanguage": "ja"',ja)
  sitemap=self.text('sitemap.xml');self.assertIn(build.SITE_URL+'software-ja.html',sitemap);self.assertIn('hreflang="ja" href="'+build.SITE_URL+'software-ja.html"',sitemap)
  self.assertIn('software-ja.html',self.text('llms.txt'))
 def test_software_needs_japanese_text(self):
  p=self.root/'content/site.json';site=json.loads(p.read_text(encoding='utf-8'))
  del site['software'][0]['ja']['note'];p.write_text(json.dumps(site),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'Japanese software text'):build.build(self.root,preview=True)
 def test_software_page_needs_a_summary_of_search_length(self):
  p=self.root/'content/site.json';site=build.read_json(p)
  site['software'][0]['summary']='Too short.';p.write_text(json.dumps(site),encoding='utf-8')
  with self.assertRaisesRegex(ValueError,'software page'):build.build(self.root,preview=True)

 def test_robots_lists_extra_documentation_sitemaps_but_not_in_preview(self):
  build.build(self.root)
  robots=self.text('robots.txt')
  self.assertIn('Sitemap: '+build.SITE_URL+'sitemap.xml',robots)
  for path in build.EXTRA_SITEMAPS:self.assertIn('Sitemap: '+build.SITE_URL+path,robots)
  build.build(self.root,preview=True)
  preview=self.text('robots.txt');self.assertIn('Disallow: /',preview);self.assertNotIn('Sitemap',preview)

 def add_term(self,slug='sample-term',kind='term',related=('japanese-note',),**changes):
  folder=self.root/'content/reference'/slug;folder.mkdir(parents=True)
  locale=lambda lang:dict(title='Sample term' if lang=='en' else '用語の例',summary='A short definition that is long enough to serve as the page summary.' if lang=='en' else '要約の例',seo_title='Sample term' if lang=='en' else '用語の例',seo_description='A description of the sample term.' if lang=='en' else '用語の説明',faq=[dict(q='What is it?' if lang=='en' else '何ですか。',a='An example.' if lang=='en' else '例です。')])
  meta=dict(kind=kind,updated='2026-10-22',related_articles=list(related),locales=dict(en=locale('en'),ja=locale('ja')));meta.update(changes)
  (folder/'meta.json').write_text(json.dumps(meta,ensure_ascii=False),encoding='utf-8')
  (folder/'en.md').write_text('## Definition'+chr(10)*2+'Text.'+chr(10),encoding='utf-8');(folder/'ja.md').write_text('## 定義'+chr(10)*2+'本文。'+chr(10),encoding='utf-8')
 def test_reference_pages_publish_in_both_languages_with_structured_data(self):
  p,m=self.meta('japanese-note');m.update(draft=False,date='2026-10-04',publish_at='2026-10-04T09:00:00+09:00');p.write_text(json.dumps(m),encoding='utf-8')
  self.add_term();build.build(self.root)
  en=self.text('glossary/sample-term.html');ja=self.text('glossary/sample-term-ja.html')
  self.assertIn('<html lang="en">',en);self.assertIn('<html lang="ja">',ja)
  self.assertIn('hreflang="ja" href="'+build.SITE_URL+'glossary/sample-term-ja.html"',en);self.assertIn('hreflang="x-default"',en)
  self.assertIn('"@type": "DefinedTerm"',en.replace('"@type":"DefinedTerm"','"@type": "DefinedTerm"'));self.assertIn('FAQPage',en);self.assertIn('What is it?',en)
  self.assertIn('FAQPage',ja)
  self.assertIn('Sample term',self.text('reference.html'))
  self.assertIn(build.SITE_URL+'glossary/sample-term-ja.html',self.text('sitemap.xml'));self.assertIn(build.SITE_URL+'glossary/sample-term.html',self.text('llms.txt'))
  self.assertIn('href="../writing/',en)
 def test_tool_page_is_a_web_application(self):
  self.add_term('sample-tool','tool');build.build(self.root)
  self.assertIn('WebApplication',self.text('tools/sample-tool.html'))
 def test_reference_page_needs_both_languages_and_known_articles(self):
  self.add_term('one-language',locales=dict(en=dict(title='x',summary='x',seo_title='x',seo_description='x')))
  with self.assertRaisesRegex(ValueError,'both ja and en'):build.build(self.root)
  shutil.rmtree(self.root/'content/reference/one-language');self.add_term('unknown-link',related=('no-such-article',))
  with self.assertRaisesRegex(ValueError,'Unknown related article'):build.build(self.root)
 def test_reference_is_absent_when_there_are_no_pages(self):
  build.build(self.root);self.assertFalse((self.root/'dist/glossary').exists())

 def publish_fixtures(self):
  for slug in ('logistic-example','japanese-note'):
   p,m=self.meta(slug);m.update(draft=False,date='2026-10-04',publish_at='2026-10-04T09:00:00+09:00');p.write_text(json.dumps(m),encoding='utf-8')
 def test_writing_index_exists_once_per_language_with_one_language_per_page(self):
  self.publish_fixtures();build.build(self.root)
  en=self.text('writing.html');ja=self.text('writing-ja.html')
  self.assertIn('<html lang="en">',en);self.assertIn('<html lang="ja">',ja)
  self.assertIn('Plotting logistic growth in R (sample)',en);self.assertNotIn('Rでロジスティック増殖を描く',en)
  self.assertIn('Rでロジスティック増殖を描く',ja);self.assertNotIn('Plotting logistic growth in R (sample)',ja)
  # An article without an English version stays in the list with a note rather than disappearing.
  self.assertIn('in Japanese',en);self.assertIn('日本語だけの技術メモ',ja)
  for page in (en,ja):
   self.assertIn('hreflang="ja" href="'+build.SITE_URL+'writing-ja.html"',page);self.assertIn('hreflang="x-default" href="'+build.SITE_URL+'writing.html"',page)
  sitemap=self.text('sitemap.xml');self.assertIn(build.SITE_URL+'writing-ja.html',sitemap);self.assertIn('hreflang="ja" href="'+build.SITE_URL+'writing-ja.html"',sitemap)
  self.assertIn('writing-ja.html',self.text('llms.txt'))
 def test_home_recent_writing_uses_english_titles(self):
  self.publish_fixtures();build.build(self.root)
  self.assertIn('Plotting logistic growth in R (sample)',self.text('index.html'))

 def test_language_feeds_carry_one_language_each(self):
  self.publish_fixtures();build.build(self.root)
  ns={'a':'http://www.w3.org/2005/Atom'}
  def titles(name):
   feed=ET.fromstring(self.text(name));return {e.find('a:id',ns).text.rsplit('/',1)[-1]:e.find('a:title',ns).text for e in feed.findall('a:entry',ns)}
  en=titles('feed-en.xml');ja=titles('feed-ja.xml')
  self.assertEqual(en['logistic-example.html'.replace('.html','-en.html')],'Plotting logistic growth in R (sample)')
  self.assertEqual(ja['logistic-example.html'],'Rでロジスティック増殖を描く（見本）')
  # An article without an English version stays in the English feed, in its original language.
  self.assertEqual(en['japanese-note.html'],'日本語だけの技術メモ（見本）')
  self.assertIn('Sitemap: '+build.SITE_URL+'feed-en.xml',self.text('robots.txt'))
  self.assertIn('href="feed-ja.xml"',self.text('index.html'))
  build.build(self.root,preview=True)
  for name in ('feed-en.xml','feed-ja.xml'):self.assertFalse((self.root/'dist'/name).exists())

 def test_article_has_reference_manager_tags_and_glossary_links(self):
  self.publish_fixtures();self.add_term(related=('logistic-example',));build.build(self.root)
  for name,lang,term_title in (('logistic-example-en.html','en','Sample term'),('logistic-example.html','ja','用語の例')):
   page=self.text('writing/'+name)
   self.assertIn('<meta name="citation_author" content="Kumakura, Daiki">',page);self.assertIn('<meta name="citation_publication_date" content="2026/10/04">',page)
   self.assertIn('<meta name="citation_language" content="'+lang+'">',page);self.assertIn('<meta name="citation_abstract_html_url" content="'+build.SITE_URL+'writing/'+name+'">',page)
   self.assertIn('<meta name="DC.creator" content="Daiki Kumakura">',page)
   self.assertIn('href="../glossary/sample-term'+('' if lang=='en' else '-ja')+'.html">'+term_title+'<',page)
   term='glossary/sample-term'+('' if lang=='en' else '-ja')+'.html'
   for path in ('writing/'+name,term):
    cite=self.text(path).split('<aside class="cite"',1)[1].split('</aside>',1)[0]
    self.assertIn('lang="'+lang+'"',cite)
    self.assertIn('href="'+build.SITE_URL+path+'"',cite)
    if path==term:self.assertIn('<em>'+term_title+'</em>',cite)
   self.assertIn('"@type": "DefinedTerm"',page.replace('"@type":"DefinedTerm"','"@type": "DefinedTerm"'))
  # An article that no term lists has no glossary section.
  self.assertNotIn('related-terms',self.text('writing/japanese-note.html'))
  # Pages that are not articles carry no citation tags.
  self.assertNotIn('citation_title',self.text('writing.html'))

 def test_sitemap_lists_article_figures_for_image_search(self):
  import struct,zlib
  self.publish_fixtures()
  folder=self.root/'content/articles/logistic-example'
  def chunk(kind,data):return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
  png=bytes([137,80,78,71,13,10,26,10])+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(bytes([0,255,0,0])))+chunk(b'IEND',b'')
  (folder/'shared/figure.png').write_bytes(png)
  for lang in ('en','ja'):
   md=folder/(lang+'.md');md.write_text(md.read_text(encoding='utf-8')+chr(10)*2+'![A figure](shared/logistic-example/figure.png)'+chr(10),encoding='utf-8')
  build.build(self.root)
  sitemap=self.text('sitemap.xml')
  self.assertIn('xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"',sitemap)
  self.assertIn('<image:loc>'+build.SITE_URL+'writing/shared/logistic-example/figure.png</image:loc>',sitemap)
  self.assertTrue((self.root/'dist/writing/shared/logistic-example/figure.png').is_file())
 def test_nested_staging_bundle_serves_canonical_shared_urls(self):
  self.publish_fixtures()
  folder=self.root/'content/articles/logistic-example'
  shared=folder/'shared'
  nested=shared/'logistic-example'
  nested.mkdir()
  for asset in tuple(shared.iterdir()):
   if asset!=nested: asset.rename(nested/asset.name)
  original=(nested/'example.zip')
  original.write_bytes(b'test companion bytes')
  fixture_svg='<svg xmlns="http://www.w3.org/2000/svg" width="30" height="20"></svg>'
  (nested/'figure.svg').write_text(fixture_svg,encoding='utf-8')
  md=folder/'en.md'
  md.write_text(md.read_text(encoding='utf-8')+chr(10)*2+'![Example](shared/logistic-example/figure.svg)'+chr(10),encoding='utf-8')
  meta=build.read_json(folder/'meta.json')
  fingerprint=build.fingerprint(folder,meta)
  for root in (shared,nested):
   cache=root/'__pycache__'
   cache.mkdir()
   (cache/'fixture.pyc').write_bytes(b'cache')
  (nested/'fixture.pyo').write_bytes(b'cache')
  self.assertEqual(build.fingerprint(folder,meta),fingerprint)
  build.build(self.root)
  out=self.root/'dist/writing/shared/logistic-example'
  self.assertEqual((out/'example.zip').read_bytes(),original.read_bytes())
  self.assertEqual((out/'figure.svg').read_text(encoding='utf-8').strip(),fixture_svg)
  self.assertFalse((out/'logistic-example').exists())
  self.assertEqual({path.name for path in out.iterdir()},
                   {path.name for path in nested.iterdir() if path.name not in ('__pycache__','fixture.pyo')})
  original.write_bytes(b'updated companion bytes')
  self.assertNotEqual(build.fingerprint(folder,meta),fingerprint)
  self.assertIn('width="30" height="20"',build.add_image_attributes('<img alt="Example" src="shared/logistic-example/figure.svg" />',{'folder':folder,'slug':'logistic-example'}))
 def test_about_page_is_listed_first_and_is_an_about_page(self):
  self.add_term('about-these-analyses','policy');build.build(self.root)
  self.assertIn('AboutPage',self.text('about/about-these-analyses.html'));self.assertIn('about/about-these-analyses-ja.html',self.text('sitemap.xml'))
  self.assertIn('About these analyses',self.text('reference.html'))
  self.assertIn('about/about-these-analyses.html',self.text('index.html'))

 def test_profile_links_are_in_the_body_of_home_profile_and_publication(self):
  build.build(self.root)
  site=build.read_json(self.root/'content/site.json')
  def body(name):
   page=self.text(name);return page[page.index('<main'):page.index('</main>')]
  for name,links in (('index.html',('orcid','scholar','linkedin','github')),('profile.html',('orcid','scholar','linkedin','github')),('publication.html',('orcid','scholar'))):
   for key in links:self.assertIn('href="'+site[key]+'" rel="me"',body(name),(name,key))

 def test_llms_full_text_has_reference_answers_and_articles(self):
  self.publish_fixtures();self.add_term();build.build(self.root)
  full=self.text('llms-full.txt')
  self.assertIn('Sample term',full);self.assertIn('What is it?',full);self.assertIn('An example.',full)
  self.assertIn('Plotting logistic growth in R (sample)',full);self.assertIn('llms-full.txt',self.text('llms.txt'))
  build.build(self.root,preview=True);self.assertFalse((self.root/'dist/llms-full.txt').exists())

if __name__=='__main__':unittest.main()


