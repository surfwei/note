# 我的 LazyNote

这里是内容工作区，不是公开站点。使用 Bun 1.4.2 或更高版本，运行 `npm install -g lazynote@1.1.0` 安装命令行工具。

## 1. 本地整理

- `notes/`：独立笔记，可按目录组织；`drafts/`：博客草稿和周报；`assets/`：附件。
- `links.md`：待收藏网址。`lazynote sync` 会联网处理这些网址、刷新归档、收录笔记和草稿、统计标签，不会自动发布或归档草稿。
- `lazynote archive`：只刷新本地归档，不处理待收藏网址。`lazynote check`：只读检查。
- `lazynote web --open`：只读浏览。`lazynote setting`：管理配置和预览发布范围，请勿分享设置链接。

旧的 `todos.md` 和 Habitica 数据仅留存，当前版本不再同步待办。

## 2. 收藏：links.md

每行只写一个真实 HTTP(S) 网址，不加标题、备注或分隔符：

```text
https://example.com/article-a
https://example.com/article-b
```

以上网址仅展示格式，请替换为自己的文章地址。

```sh
lazynote link
```

命令获取公开元信息并生成标签，文章还需成功保存正文。成功后存入 `links/年/月/标题-标识.md` 并移除入口链接；失败项保留。`lazynote link --retry` 只补全已收藏项。

## 3. 博客：drafts/任意文件名.md

例如新建 `drafts/我的文章.md`：

```md
# 我的文章

在这里写正文，可以继续补充章节。
```

```sh
# 可选：写作尚未完成时先生成标签
lazynote tag drafts/我的文章.md

# 写完后归档；没有标签也可以
lazynote blog drafts/我的文章.md
```

归档保存到 `blogs/年/月/原文件名.md`。成功后移走草稿；若从 `notes/` 生成博客，原笔记保留。默认不调用模型，只有 `blog --tag` 会先打标签。

## 4. 哪些内容会公开？

| 内容 | 规则 | 撤下方式 |
| --- | --- | --- |
| 独立笔记 | [config/publish.yml](config/publish.yml) 是黑名单。当前 `notes/` 整个目录被排除 | 在 `exclude` 中排除路径，或在笔记文件头标记 `private: true` |
| 博客 | 未排除的归档公开正文 | 排除 `blogs/` 下的对应路径 |
| 收藏 | 未排除的归档只展示标题、标签和原网址 | 排除 `links/` 下的对应路径 |
| 草稿 | `drafts/` 不参与发布 | 无需列入黑名单 |

只维护 `config/publish.yml`。新增博客和收藏默认可公开，`exclude: []` 不排除任何路径。可以用 `links/**/*-标识.md` 排除单条收藏，也可排除附件。发布前检查原文、文件头、附件和引用。撤下内容要重新部署，不能清除 Git 历史。

### 预览与部署

在工作区根目录预览本次允许导出的内容，不会部署：

```sh
preview=$(mktemp -d)
git init -q "$preview"
lazynote publish "$preview" --preview
```

向 `master` 推送或在 GitHub Actions 选择 `master` 手动运行 [Publish LazyNote site](.github/workflows/pages.yml) 时，工作流从 npm 安装固定版本的 LazyNote，在独立临时仓库导出，按 `.lazynote-site` 校验路径和文件摘要，只上传 `site/` 中通过校验的静态文件。无需提交导出产物。首次部署在仓库 Settings → Pages 将 Source 设为 GitHub Actions。

Actions 只能读取已提交的内容。提交时请核对发布规则、选定归档及引用的附件。**Pages 规则不保护源仓库**：若源仓库公开，提交进去的原文件和历史也能被读取。

## 5. 配置与备份

- `config/settings.yml` 管理阅读偏好，`config/taxonomy.yml` 管理分类和标签，`config/seo.yml` 管理站点信息。
- 本机 `config/models.yml` 引用 `.env` 中的密钥。新收藏和自动打标签可能产生模型费用，发布不需要模型或密钥。
- 备份整个工作区，包括 `.lazynote/` 的索引和原文历史。不要提交密钥、私人草稿和索引。重复运行 `lazynote init` 只补缺失文件，不会升级已有的自定义工作流。
