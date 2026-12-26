/** 読み込める音声の形式(アプリの FileAccess.audioExtensions のうち、よく使われるもの)。名前は言語によらない */
export const SOURCE_FORMATS = ['MP3', 'M4A', 'AAC', 'WAV', 'FLAC', 'AIFF', 'OGG', 'Opus', 'WMA', 'AC3', 'ALAC', 'APE', 'WV', 'TTA', 'MPC', 'AMR', 'CAF', 'DSF', 'MKA'] as const;

/** 音声を取り出せる動画の形式(アプリの FileAccess.videoExtensions のうち、よく使われるもの) */
export const VIDEO_SOURCE_FORMATS = ['MP4', 'MOV', 'MKV', 'AVI', 'WMV', 'FLV', 'WebM'] as const;

/** 最初の画面の円に出す組み合わせ(変換前 → 変換後) */
export const PAIRS: readonly (readonly [string, string])[] = [
	['WAV', 'MP3'], ['FLAC', 'M4A'], ['M4A', 'MP3'], ['MP4', 'MP3'], ['WMA', 'MP3'], ['OGG', 'M4A'], ['MP3', 'WAV'], ['AIFF', 'FLAC'],
];
