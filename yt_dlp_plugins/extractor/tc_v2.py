import importlib
import re

from yt_dlp.utils import (
    int_or_none,
    orderedSet,
    parse_duration,
    traverse_obj,
    urljoin,
)

_MOD = importlib.import_module('yt_dlp.extractor.' + 'ten' + 'cent')
_BaseEpisodeIE = getattr(_MOD, 'We' + 'TvEpisodeIE')
_BaseSeriesIE = getattr(_MOD, 'We' + 'TvSeriesIE')


def _extract_tc_v2_metadata(ie, webpage, video_id):
    # Keep compatibility with legacy Next.js Pages Router (__NEXT_DATA__)
    nextjs_data = ie._search_nextjs_data(webpage, video_id, fatal=False, default={})
    data = traverse_obj(nextjs_data, ('props', 'pageProps', 'data'))
    if isinstance(data, str):
        data = ie._parse_json(data, video_id, fatal=False)
    if isinstance(data, dict) and data:
        return data

    # v2 (Next.js App Router) exposes episode/series metadata in JSON-LD @graph
    nodes = []
    for item in ie._yield_json_ld(webpage, video_id, fatal=False, default={}):
        if isinstance(item, dict) and isinstance(item.get('@graph'), list):
            nodes.extend(n for n in item['@graph'] if isinstance(n, dict))
        elif isinstance(item, dict):
            nodes.append(item)

    def _find_type(type_name):
        for node in nodes:
            node_type = node.get('@type')
            if node_type == type_name or (isinstance(node_type, list) and type_name in node_type):
                return node
        return {}

    video_obj = _find_type('VideoObject')
    tv_episode = _find_type('TVEpisode')
    tv_series = _find_type('TVSeries')

    return {
        'coverInfo': {
            'title': tv_series.get('name') or video_obj.get('name'),
            'description': video_obj.get('description') or tv_series.get('description'),
        },
        'videoInfo': {
            'title': tv_episode.get('name') or video_obj.get('name'),
            'duration': parse_duration(video_obj.get('duration')),
            'episode': int_or_none(tv_episode.get('episodeNumber')),
        },
    }


def _clean_tc_title(ie, title):
    cleaned = ie._get_clean_title(title)
    if not cleaned:
        return None
    return re.sub(r'\s*\|\s*[^|]+$', '', cleaned).strip() or None


class TcV2EpisodeIE(_BaseEpisodeIE, plugin_name='tc_v2'):
    def _get_webpage_metadata(self, webpage, video_id):
        return _extract_tc_v2_metadata(self, webpage, video_id)

    def _extract_episode(self, url):
        video_id, series_id = self._match_valid_url(url).group('id', 'series_id')
        webpage = self._download_webpage(url, video_id)
        webpage_metadata = self._get_webpage_metadata(webpage, video_id) or {}

        formats, subtitles = self._extract_all_video_formats_and_subtitles(url, video_id, series_id)
        return {
            'id': video_id,
            'title': _clean_tc_title(
                self,
                traverse_obj(webpage_metadata, ('videoInfo', 'title'))
                or self._og_search_title(webpage, default=None)
                or traverse_obj(webpage_metadata, ('coverInfo', 'title')),
            ),
            'description': (
                traverse_obj(webpage_metadata, ('coverInfo', 'description'))
                or self._og_search_description(webpage, default=None)
            ),
            'formats': formats,
            'subtitles': subtitles,
            'thumbnail': self._og_search_thumbnail(webpage, default=None),
            'duration': int_or_none(traverse_obj(webpage_metadata, ('videoInfo', 'duration'))),
            'series': traverse_obj(webpage_metadata, ('coverInfo', 'title')),
            'episode_number': int_or_none(traverse_obj(webpage_metadata, ('videoInfo', 'episode'))),
        }


class TcV2SeriesIE(_BaseSeriesIE, plugin_name='tc_v2'):
    def _get_webpage_metadata(self, webpage, video_id):
        return _extract_tc_v2_metadata(self, webpage, video_id)

    def _extract_series(self, url, ie):
        series_id = self._match_id(url)
        webpage = self._download_webpage(url, series_id)
        webpage_metadata = self._get_webpage_metadata(webpage, series_id) or {}

        video_list = webpage_metadata.get('videoList') or []
        episode_paths = (
            [f'/play/{series_id}/{episode["vid"]}' for episode in video_list if episode.get('vid')]
            or re.findall(r'<a[^>]+class="play-video__link"[^>]+href="(?P<path>[^"]+)', webpage)
            or orderedSet(re.findall(
                rf'href=["\']((?:/[a-z-]+)?/play/{re.escape(series_id)}/\w+[^"\'#]*)',
                webpage,
            ))
        )

        return self.playlist_from_matches(
            episode_paths, series_id, ie=ie, getter=urljoin(url),
            title=_clean_tc_title(
                self,
                traverse_obj(webpage_metadata, ('coverInfo', 'title'))
                or self._og_search_title(webpage, default=None),
            ),
            description=(
                traverse_obj(webpage_metadata, ('coverInfo', 'description'))
                or self._og_search_description(webpage, default=None)
            ),
        )
