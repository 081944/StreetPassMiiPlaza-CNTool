## 简介
这是一个3DS游戏StreetPass Mii Plaza（瞬缘广场）的汉化说明及脚本工具。  
注意：此说明只针对于`日版`游戏，欧美版或其它版本可能通用需要自行尝试。  
主要包含如下内容：
- 解包、重新打包。
- 文本文件解包、处理、重新打包。
- 字库文件的处理。

此游戏汉化不涉及图片内容，所有内容只存储于文本中。  
本项目包含所有文本的翻译文件，存放在`JsonFile`文件夹下，目前是AI翻译完成，未人工校对完成状态。


## 解包 重新打包
因游戏的特殊性，本体是机器自带的，只需要处理升级补丁就可以了。游戏的补丁请自行解决。  
补丁的解包打包可以使用[HackingToolkit3DS](https://github.com/Cyanol/HackingToolkit3DS)工具进行。  
解包后游戏文本在message/JP_Japanese/message文件夹下，文件格式为bmsm的文件。  
此文件夹下的文件包含了本体文本，补丁文本，DLC文本等内容。
字库文件则在font/LA4文件夹下，里面多个字库文件对应不同的得到内部小游戏，需要针对不同的游戏制作对应的字库文件。


## 文本文件处理
对于提取出来的bmsm格式文本文件，可以使用[bms2json](https://github.com/AbdyyEee/bms2json)进行提取跟重新打包，提取出来的为json格式。  
在本项目`JsonFile`文件夹下包含了所有的已翻译完成的json文件，可供参考。  
并在`CSVFile`文件夹下放了部分包含原文跟翻译后内容的csv文件，其他部分丢失了，只能做部分参考了。  
在`Scripts`文件夹下提供了几个简单脚本进行json，csv互相转换以及从json文件中字库集的提取。

字库文件处理则略微棘手。需要学习一下[CTR_FontConverter](https://aromakitsune.github.io/3DS-System-Font-Customization)的使用，点击链接下滑即可看到CTR Font Converter的工具地址。在使用脚本提取出来字符集后将其导入到`CTR_FontConverter`中，生成bcfnt格式的字库即可。


脚本代码写的及其潦草，还请多多担待。个人原因项目无法再继续开展下去了，如果帮到了你继续研究本游戏汉化那就值得了。