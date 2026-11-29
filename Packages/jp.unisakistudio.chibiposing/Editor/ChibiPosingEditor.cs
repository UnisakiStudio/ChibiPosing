using jp.unisakistudio.chibiposing;
using jp.unisakistudio.posingsystemeditor;
using UnityEditor;
using UnityEditor.SceneManagement;
using VRC.SDK3.Avatars.Components;

namespace jp.unisakistudio.chibiposingeditor
{
    internal static class ChibiPosingMenu
    {
        private const string MenuPath = "GameObject/ゆにさきスタジオ/ちびっこポーズツール追加";

        [InitializeOnLoadMethod]
        private static void RegisterTranslations()
        {
            PosingSystemLocalization.RegisterProductCatalog(
                "Packages/jp.unisakistudio.chibiposing/Editor/ChibiPosingTranslations.json");
        }

        [MenuItem(MenuPath, false, 20)]
        private static void AddToAvatar()
        {
            PosingSystemMenuItems.AddPrefab("ちびっこポーズ");
        }

        [MenuItem(MenuPath, true)]
        private static bool CanAddToAvatar()
        {
            var target = Selection.activeGameObject;
            return target != null && !EditorUtility.IsPersistent(target)
                && PrefabStageUtility.GetPrefabStage(target) == null
                && target.GetComponent<VRCAvatarDescriptor>() != null
                && target.GetComponentInChildren<ChibiPosing>(true) == null;
        }
    }

    [CustomEditor(typeof(ChibiPosing))]
    public sealed class ChibiPosingEditor : PosingSystemEditor
    {
        private bool licensed;

        public override void OnInspectorGUI()
        {
            if (!licensed) licensed = HasProductLicense();
            if (licensed)
            {
                base.OnInspectorGUI();
                return;
            }

            EditorGUILayout.HelpBox("ちびっこポーズツールのインストーラーをこのプロジェクトにインポートしてください。", MessageType.Info);
        }

        private static bool HasProductLicense()
        {
            try
            {
#if UNITY_EDITOR_WIN
                using var key = Microsoft.Win32.Registry.CurrentUser.OpenSubKey(@"SOFTWARE\UnisakiStudio");
                return key?.GetValue("chibiposing") as string == "licensed";
#elif UNITY_EDITOR_OSX || UNITY_EDITOR_LINUX
#if UNITY_EDITOR_OSX
                var root = System.Environment.GetFolderPath(System.Environment.SpecialFolder.ApplicationData);
#else
                var root = System.IO.Path.Combine(System.Environment.GetEnvironmentVariable("HOME"), ".local", "share");
#endif
                var path = System.IO.Path.Combine(root, "UnisakiStudio", "chibiposing.lic");
                return System.IO.File.Exists(path) && System.IO.File.ReadAllText(path) == "licensed";
#else
                return false;
#endif
            }
            catch (System.IO.IOException) { return false; }
            catch (System.UnauthorizedAccessException) { return false; }
            catch (System.Security.SecurityException) { return false; }
        }
    }
}

