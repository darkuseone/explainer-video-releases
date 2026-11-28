| [HyperFrames](hyperframes.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | ДОБАВЛЕН |
| [Line Art Animation](line-art-animation.md) | [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | MIT | ДОБАВЛЕН |
| [Sakuga VFX](sakuga-vfx.md) | [finktheartist/sakuga-vfx](https://github.com/finktheartist/sakuga-vfx) | MIT | ДОБАВЛЕН |
| [Rough.js](rough.md) | [rough-stuff/rough](https://github.com/rough-stuff/rough) | MIT | ДОБАВЛЕН |
| [Motion Canvas](motion-canvas.md) | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | MIT | ДОБАВЛЕН как справочник |
| [Scarlet](scarlet.md) | [Forward-Future/scarlet](https://github.com/Forward-Future/scarlet) | MIT | ПРИЛОЖЕНИЕ ПРОПУЩЕНО |
| [Video Use (browser-use)](video-use.md) | [browser-use/video-use](https://github.com/browser-use/video-use) | MIT | ДОБАВЛЕН |
| [Real-ESRGAN](real-esrgan.md) | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | ДОБАВЛЕН как условный справочник |
| [Three.js](three-js.md) | [mrdoob/three.js](https://github.com/mrdoob/three.js) | MIT | ДОБАВЛЕН как справочник |
| [Blender MCP](mcp-for-blender.md) | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | ПРОПУЩЕН |
| [Meng To Skills](mengto-skills.md) | [MengTo/Skills](https://github.com/MengTo/Skills) | MIT | ДОБАВЛЕН как каталог |
| [Impeccable](impeccable.md) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | ДОБАВЛЕН условно |
| [Hallmark](hallmark.md) | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | ДОБАВЛЕН условно |
| [Remotion](remotion.md) | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Remotion License | ДОБАВЛЕН как справочник: уже в стеке |
| [FFmpeg](ffmpeg.md) | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | ДОБАВЛЕН как справочник: уже в стеке |

## Общие правила безопасности для этих инструментов
- Телеметрия: `export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1` перед любым запуском HyperFrames/Impeccable.
- Ключи (`ELEVENLABS_API_KEY`, `GH_TOKEN`, `HEYGEN`) только из окружения, не печатать и не писать в файлы. `video-use` читает ключ ElevenLabs из окружения: транскрибировать только футаж с речью.
- Никаких `curl | sh` и `npx ... install` в корень проекта. Платные функции (HyperFrames Pro, `media-use` с кредитами HeyGen, Seedance/RunPod из скиллов Meng To) без явного разрешения Маркуса не включать.
- Mixkit-файлы и любые ключи в Git не коммитить.
- Полностью проверенные на боксе: HyperFrames (render 1080×1920@25), Line Art Animation (capture 50 кадров → mp4), Rough.js (детерминированный SVG), video-use (`grade.py`), Sakuga VFX (страница компонента), Hallmark sloplint.
