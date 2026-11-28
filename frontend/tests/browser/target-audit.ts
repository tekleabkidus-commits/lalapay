import type {Page} from '@playwright/test';

/** Includes navigation, error links and native disclosure controls, including disabled controls. */
export const interactiveTargets = 'button:visible,input:visible,select:visible,textarea:visible,a[href]:visible,summary:visible,[role="button"]:visible,[role="option"]:visible';
export async function undersizedTargets(page:Page) {
  return page.locator(interactiveTargets).evaluateAll(nodes=>nodes.map(n=>({
    element:n.tagName.toLowerCase(),label:n.getAttribute('aria-label')||n.textContent?.trim()||n.getAttribute('id'),
    width:n.getBoundingClientRect().width,height:n.getBoundingClientRect().height
  })).filter(n=>n.width<44||n.height<44));
}
